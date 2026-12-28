"""Offline scratch narration for timing previews. No downloads or API calls."""
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

import numpy as np


def _record(engine, apple, speaker, rate, source, wav):
    if apple:
        args = ["-v", speaker, "-r", str(rate), "-o", str(wav), "--data-format=LEI16@24000"]
    else:
        args = ["-v", speaker, "-s", str(rate), "-w", str(wav), "-b", "1"]
    wav.unlink(missing_ok=True)  # Only the previous attempt inside our temporary directory.
    result = subprocess.run([engine, *args, "-f", str(source)], capture_output=True, timeout=60)
    if result.returncode or not wav.is_file():
        raise RuntimeError(result.stderr.decode(errors="replace")[-300:] or "No recording produced")
    with wave.open(str(wav), "rb") as f:
        if f.getsampwidth() != 2 or f.getnchannels() != 1:
            raise RuntimeError("Expected mono PCM16 speech")
        rate = f.getframerate()
        raw = f.readframes(f.getnframes())
        if rate <= 0 or len(raw) != f.getnframes() * 2:
            raise RuntimeError("Voice produced a truncated or invalid recording")
        audio = np.abs(np.frombuffer(raw, "<i2").astype("f4"))
        active = np.flatnonzero(audio >= max(4, audio.max(initial=0) * .003))
        if not len(active) or active[-1] - active[0] < .03 * rate:
            raise RuntimeError("Voice produced empty or silent audio")
        # Match sound._fit even when the engine emits no head or tail padding.
        left = max(0, active[0] - round(.025 * rate))
        right = min(len(audio), active[-1] + 1 + round(.035 * rate))
        return (right - left) / rate


def _take(engine, apple, speaker, wpm, folder, target, text, seconds):
    source = folder / "line.txt"
    source.write_text(text + "\n", encoding="utf-8")
    wav = folder / target.name
    rate = wpm
    for _ in range(3):
        spoken = _record(engine, apple, speaker, rate, source, wav)
        if not seconds:
            return
        tempo = spoken / (seconds - min(.05, seconds * .06))
        if .76 <= tempo <= 1.55:
            return
        rate = min(450, max(80, round(rate * tempo)))
    raise RuntimeError(f"{target.name} cannot fit the current block. Adjust its duration.")


def synthesize(episode: Path, plan: dict, voice: str | None = None) -> None:
    """Write one WAV per block only after the entire preview voice pass succeeds."""
    language = plan.get("language", "en").replace("_", "-").split("-", 1)[0].lower()
    wpm = round(plan.get("wpm", 223))
    if language not in ("id", "en") or not 80 <= wpm <= 450:
        raise ValueError("Use language id or en and a rate of 80–450 words/min")
    if voice is not None and not re.fullmatch(r"[\w][\w .()+-]*", voice):
        raise ValueError("Invalid local voice name")
    directory = episode / "voice"
    directory.mkdir(exist_ok=True)
    if (directory / "narration.wav").exists():
        raise FileExistsError("Existing narration.wav takes precedence")
    lines = {}
    for block in plan["blocks"]:
        name, raw = str(block["id"]), block["text"]
        if not re.fullmatch(r"[A-Za-z0-9_-]+", name) or name.lower() == "narration":
            raise ValueError(f"Invalid block id: {name}")
        target = directory / f"{name}.wav"
        if target.exists() or target.is_symlink() or target in lines:
            raise FileExistsError(target)
        # Both engines interpret double brackets. eSpeak also accepts control bytes.
        if not raw.strip() or "[[" in raw or re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", raw):
            raise ValueError(f"{name}: use plain text without embedded speech commands")
        seconds = (block.get("end_frame", 0) - block.get("start_frame", 0)) / plan.get("fps", 60)
        lines[target] = (" ".join(raw.split()), seconds)
    if not lines:
        raise ValueError("No blocks to narrate")
    engines = ["espeak-ng", "espeak"]
    if sys.platform == "darwin":
        engines.insert(0, "say")
    failures = []
    for name in engines:
        engine = shutil.which(name)
        if not engine:
            continue
        apple = name == "say"
        default = {"en": "Samantha", "id": "Damayanti"}[language] if apple else language
        with TemporaryDirectory(dir=directory) as temp:
            folder = Path(temp)
            try:
                for target, (text, seconds) in lines.items():
                    _take(engine, apple, voice or default, wpm, folder, target, text, seconds)
            except (RuntimeError, wave.Error, EOFError, OSError, subprocess.TimeoutExpired) as exc:
                failures.append(f"{name}: {exc}")
                continue
            for target in lines:
                with target.open("xb") as dest:
                    dest.write((folder / target.name).read_bytes())
            return
    reason = ". ".join(failures) or "Install a system voice for macOS say or use espeak-ng"
    raise RuntimeError("No working local speech engine. " + reason)
