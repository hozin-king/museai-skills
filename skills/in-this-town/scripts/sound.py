"""Build sample-aligned narration, music and optional impact stems for a short."""
import json
import math
from pathlib import Path
import re
import subprocess
import wave

import numpy as np

RATE = 48_000
PCM = ["-ar", str(RATE), "-ac", "2", "-f", "f32le"]
MUSIC = {".wav", ".m4a", ".mp3", ".aac", ".flac", ".ogg", ".opus"}


def _ffmpeg(args, audio=None):
    result = subprocess.run(
        ["ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-xerror", *args],
        input=None if audio is None else audio.astype("<f4", copy=False).tobytes(),
        capture_output=True,
    )
    if result.returncode:
        raise ValueError("FFmpeg audio error: " + result.stderr.decode(errors="replace")[-800:])
    return result


def _pcm(args, audio=None):
    data = _ffmpeg([*args, *PCM, "pipe:1"], audio).stdout
    return np.frombuffer(data, "<f4").reshape(-1, 2)


def _read(path, limit):
    if not path.is_file():
        raise FileNotFoundError(f"Missing audio: {path}")
    samples = _pcm(["-protocol_whitelist", "file", "-i", str(path.resolve()), "-map", "0:a:0",
                    "-af", f"aresample={RATE},atrim=end_sample={limit}"])
    if (len(samples) < RATE // 20 or not np.isfinite(samples).all()
            or np.ptp(samples, axis=0).max() < .001):
        raise ValueError(f"{path.name}: silent, corrupt or too short")
    return samples


def _measure(audio):
    result = _ffmpeg([*PCM, "-i", "pipe:0", "-af",
                      "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
                      "-f", "null", "-"], audio)
    log = result.stderr
    values = json.loads(log[log.rfind(b"{"):log.rfind(b"}") + 1])
    info = {"lufs": float(values["input_i"]), "dbtp": float(values["input_tp"])}
    if not all(map(math.isfinite, info.values())):
        raise ValueError("Cannot measure loudness. Check for silent or very short audio.")
    return info


def _fade(audio, attack=.005, release=.008):
    for side, seconds in ((audio, attack), (audio[::-1], release)):
        n = min(round(seconds * RATE), len(audio) // 2)
        side[:n] *= np.sin(np.linspace(0, np.pi / 2, n))[:, None] ** 2


def _active(audio, label):
    # Keep quiet consonants. Only inspect the two outer edges, never internal gaps.
    peak = np.max(np.abs(audio), axis=1)
    active = np.flatnonzero(peak >= max(.0001, peak.max() * .003))
    if not len(active) or active[-1] - active[0] < .03 * RATE:
        raise ValueError(f"{label}: no usable speech")
    return int(active[0]), int(active[-1]) + 1


def _fit(path, length):
    limit = length * 2 + 5 * RATE
    raw = _read(path, limit)
    if len(raw) == limit:
        raise ValueError(f"{path.name}: recording too long. Re-time the block.")
    first, last = _active(raw, path.name)
    left, right = max(0, first - 1200), min(len(raw), last + 1680)
    phrase = raw[left:right].copy()
    _fade(phrase)
    pause = min(round(.05 * RATE), round(length * .06))
    tempo = len(phrase) / (length - pause)
    if not .70 <= tempo <= 1.65:
        raise ValueError(f"{path.name}: {tempo:.2f}x outside 0.70–1.65x. "
                         "Re-time the block or regenerate the narration.")
    # Flush the time stretcher into a silent tail before enforcing the block edge.
    padded = np.pad(phrase, ((0, round(.12 * RATE)), (0, 0)))
    stretched = _pcm([*PCM, "-i", "pipe:0", "-af", f"atempo={tempo:.10f}"], padded)
    if _active(stretched, path.name)[1] > length:
        raise ValueError(f"{path.name}: speech would be cut. Extend the block.")
    clip = stretched[:length].copy()
    _fade(clip)
    details = dict(source=path.name, source_seconds=len(raw) / RATE,
                   trim_start_s=left / RATE, trim_end_s=(len(raw) - right) / RATE,
                   tempo=tempo)
    return clip, details


def _narration(directory, blocks, fps, n):
    continuous = directory / "narration.wav"
    timed = continuous.is_file()
    voice = np.zeros((n, 2), np.float32)
    if timed:
        raw = _read(continuous, n + RATE)
        if len(raw) == n + RATE or _active(raw, continuous.name)[1] > n:
            raise ValueError("narration.wav exceeds the episode. Re-time it before mixing.")
        voice[:min(n, len(raw))] = raw[:n]
        _fade(voice)
    report = []
    previous = 0
    for block in blocks:
        name = str(block["id"])
        a, b = (round(block[k] * RATE / fps) for k in ("start_frame", "end_frame"))
        if not re.fullmatch(r"[A-Za-z0-9_-]+", name) or not previous == a < b <= n:
            raise ValueError(f"Invalid block id or timing: {name}")
        previous = b
        if timed:
            details = dict(source=continuous.name, source_seconds=len(raw) / RATE,
                           trim_start_s=0, trim_end_s=0, tempo=1)
        else:
            clip, details = _fit(directory / f"{name}.wav", b - a)
            voice[a:a + len(clip)] = clip
        first, last = _active(voice[a:b], name)
        report.append(dict(id=name, start_s=a / RATE, end_s=b / RATE,
                           audible_start_s=(a + first) / RATE,
                           audible_end_s=(a + last) / RATE, **details))
    if previous != n:
        raise ValueError("Narration blocks must cover the episode")
    return voice, report, timed


def _bed(source, n):
    source = source[:n]
    # A complementary raised-cosine overlap avoids a jump at each loop seam.
    bed = np.empty((n, 2), np.float32)
    cursor = len(source)
    bed[:cursor] = source
    overlap = min(RATE // 5, cursor // 6)
    ramp = np.sin(np.linspace(0, np.pi / 2, overlap))[:, None] ** 2
    while cursor < n:
        bed[cursor - overlap:cursor] *= 1 - ramp
        bed[cursor - overlap:cursor] += ramp * source[:overlap]
        used = min(n - cursor, len(source) - overlap)
        bed[cursor:cursor + used] = source[overlap:overlap + used]
        cursor += used
    _fade(bed, .095, .87)
    return bed


def _duck(bed, cues):
    """Ease the music down before a key line. Overlaps use the deepest cut."""
    if not isinstance(cues, list):
        raise ValueError("music_ducks must be a list")
    if not cues:
        return
    envelope = np.ones(len(bed), np.float32)
    attack, release = round(.12 * RATE), round(.25 * RATE)
    fade_in = np.sin(np.linspace(0, np.pi / 2, attack)) ** 2
    fade_out = np.cos(np.linspace(0, np.pi / 2, release)) ** 2
    for cue in cues:
        if not isinstance(cue, dict) or any(
                type(cue.get(k)) not in (int, float) or not math.isfinite(cue[k])
                for k in ("start", "end", "db")):
            raise ValueError("Each music_ducks cue needs numeric start, end and db")
        a, b = (round(cue[key] * RATE) for key in ("start", "end"))
        if (cue["start"] < 0 or not 0 <= a < b <= len(bed)
                or not -24 <= cue["db"] < 0):
            raise ValueError("music_ducks must fit the episode with -24 <= db < 0")
        gain = 10 ** (cue["db"] / 20)
        left, right = max(0, a - attack), min(len(bed), b + release)
        envelope[left:a] = np.minimum(envelope[left:a], 1 - (1 - gain) * fade_in[attack - a + left:])
        envelope[a:b] = np.minimum(envelope[a:b], gain)
        envelope[b:right] = np.minimum(envelope[b:right], 1 - (1 - gain) * fade_out[:right - b])
    bed *= envelope[:, None]


def _boom(at, n, voice_lufs):
    if isinstance(at, bool) or not isinstance(at, (int, float)) or not 0 <= at <= n / RATE - .05:
        raise ValueError("boom_at must leave at least 50 ms before the end")
    start = round(at * RATE)
    t = np.arange(min(n - start, round(.8 * RATE))) / RATE
    phase = 2 * np.pi * (45 * t + 4 * (1 - np.exp(-14 * t)))
    hit = np.sin(phase) * np.exp(-6 * t) * 10 ** ((voice_lufs + 5) / 20)
    effect = np.zeros((n, 2), np.float32)
    effect[start:start + len(t)] = hit[:, None]
    _fade(effect[start:start + len(t)], .006, .055)
    return effect


def _master(stems, voice_info):
    # Measure first. Apply a shared gain so unity-gain stems reconstruct the mix.
    summed = sum(stems.values())
    measured = voice_info if len(stems) == 1 else _measure(summed)
    gain_db = -14 - measured["lufs"]
    n = len(summed)
    hop = RATE // 200
    points = np.arange(0, n, hop)
    peaks = np.maximum.reduce([
        np.maximum.reduceat(np.max(np.abs(x), axis=1), points)
        for x in (summed, *stems.values())
    ])
    ceiling_db = -1.7
    for _ in range(5):
        gain = 10 ** (gain_db / 20)
        # Only reduce transients when necessary. Link channels and stems, with
        # one 5 ms interval of lookahead and a gradual release over up to 100 ms.
        cap = 10 ** (ceiling_db / 20)
        limits = np.minimum(gain, cap / np.maximum(peaks, 1e-8))
        edge = np.minimum(np.r_[gain, limits], np.r_[limits, gain])
        for i in range(1, len(edge)):
            edge[i] = min(edge[i], edge[i - 1] + gain / 20)
        scale = np.interp(np.arange(n), np.arange(len(edge)) * hop, edge).astype("f4")[:, None]
        pcm = {k: np.rint(x * scale * 32768).astype("<i2") for k, x in stems.items()}
        mix = sum(x.astype(np.int32) for x in pcm.values())
        if np.abs(mix).max() >= 32768:
            raise ValueError("Clipping in stem sum")
        final = _measure(mix.astype("f4") / 32768)
        if final["dbtp"] <= -1.5 and abs(final["lufs"] + 14) <= .5:
            return pcm, mix.astype("<i2"), final
        gain_db += -14 - final["lufs"]
        ceiling_db -= max(0, final["dbtp"] + 1.7)
    raise ValueError(f"Master outside loudness or peak limits: {final}. Check narration dynamics.")


def _write(path, pcm):
    with path.open("xb") as stream, wave.open(stream, "wb") as wav:
        wav.setparams((2, 2, RATE, len(pcm), "NONE", "not compressed"))
        wav.writeframes(pcm.tobytes())


def mix_audio(episode: Path, plan: dict, timeline: dict, out: Path) -> Path:
    """Render a fresh build and populate timeline['audio'] with stems only."""
    fps = plan["fps"]
    duration = plan["duration_frames"] / fps
    n = round(duration * RATE)
    if duration < .5 or not plan["blocks"]:
        raise ValueError("Need narration blocks and at least 0.5 seconds for loudness analysis")
    for path in (out / "audio", out / "mix.wav", out / "audio-report.json"):
        if path.exists() or path.is_symlink():
            raise FileExistsError(f"Use a fresh build directory. Already exists: {path}")
    music = [p for p in episode.glob("music.*") if p.suffix.lower() in MUSIC]
    if len(music) > 1:
        raise ValueError("Choose just one music.* file")
    voice, blocks, timed = _narration(episode / "voice", plan["blocks"], fps, n)
    stems = {"voice": voice}
    voice_info = _measure(voice)
    voice_lufs = voice_info["lufs"]
    if music:
        source = _read(music[0], n)
        bed = _bed(source, n)
        bed *= 10 ** ((voice_lufs - 12 - _measure(bed)["lufs"]) / 20)
        # Normalize before ducking to avoid lifting un-ducked sections.
        _duck(bed, plan.get("music_ducks", []))
        stems["music"] = bed
    if plan.get("boom_at") is not None:
        stems["boom"] = _boom(plan["boom_at"], n, voice_lufs)
    pcm, mix, master = _master(stems, voice_info)
    report = dict(rate=RATE, samples=n, duration_s=n / RATE, blocks=blocks,
                  master=master, boom_at=plan.get("boom_at"), pre_timed=timed,
                  alignment=("Use absolute narration.wav timestamps." if timed else
                             "Estimate each word boundary at start_s + (source_s - trim_start_s) / tempo.")
                  + " Verify boundaries against audio/voice.wav before captioning.")
    report["voice"] = master if len(stems) == 1 else _measure(pcm["voice"].astype("f4") / 32768)
    if music:
        report["music"] = _measure(pcm["music"].astype("f4") / 32768)
        report["music"].update(source=music[0].name, looped=len(source) < n,
                               ducks=plan.get("music_ducks", []), base_gap_lu=12)
        report["gap_lu"] = round(report["voice"]["lufs"] - report["music"]["lufs"], 2)
    labels = {"voice": "A1 · Narration", "music": "A2 · Music", "boom": "A3 · Boom"}
    tracks = []
    (out / "audio").mkdir(parents=True)
    for name, samples in pcm.items():
        path = f"audio/{name}.wav"
        _write(out / path, samples)
        tracks.append(dict(path=path, track=labels[name], start=0,
                           duration=round(duration, 6), volume=1))
    _write(out / "mix.wav", mix)
    with (out / "audio-report.json").open("x", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2, allow_nan=False)
        f.write("\n")
    timeline["audio"] = tracks
    return out / "mix.wav"
