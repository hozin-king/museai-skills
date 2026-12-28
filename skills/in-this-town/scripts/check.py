"""Local QA of the encoded movie. Technical results never imply editorial approval."""
from __future__ import annotations

import json
import math
import re
import subprocess
import unicodedata
from fractions import Fraction
from pathlib import Path

from PIL import Image, ImageDraw

import captions


def _boundaries(plan, timeline):
    """Locate the first frame on each side of every block, shot or overlay transition."""
    fps, total = plan["fps"], plan["duration_frames"]
    edges = {b.get("start_frame", 0) for b in plan["blocks"]}
    edges.update(s["start_frame"] for s in plan.get("shots", []))
    for graphic in timeline.get("graphics", []):
        edges.update(round(graphic[k] * fps) for k in ("start", "end"))
    return sorted(i for i in edges if 0 < i < total)


def _measure(movie, fps, frames, edges):
    # Measure the encoded delivery, including AAC overshoot. Decode both tracks
    # fully, sampling thumbnails only *after* cadence, black and freeze checks.
    meta = subprocess.run(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(movie)],
        capture_output=True, check=True,
    )
    probe = json.loads(meta.stdout)
    streams = probe["streams"]
    video = next((s for s in streams if s["codec_type"] == "video"), None)
    audio = next((s for s in streams if s["codec_type"] == "audio"), None)
    if not video or not audio:
        raise ValueError("Trek video atau audio tidak ditemukan.")

    step = max(1, round(fps / 4))
    opening = math.ceil(fps * 1.5)
    select = f"not(mod(n,{fps}))+lt(n,{opening})*not(mod(n,{step}))+eq(n,{frames - 1})"
    # Flat sums with about a hundred terms exhaust FFmpeg's expression depth.
    spans = [f"between(n,{i - 1},{i})" for i in edges]
    select += "".join("+(" + "+".join(spans[i:i + 16]) + ")" for i in range(0, len(spans), 16))
    result = subprocess.run([
        "ffmpeg", "-hide_banner", "-nostats", "-nostdin", "-xerror", "-i", str(movie),
        "-map", "0:v:0", "-vf",
        f"vfrdet,blackdetect=d=0.3,freezedetect=n=-50dB:d=1,select='{select}',scale=180:320",
        "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "pipe:1",
        "-map", "0:a:0", "-af",
        "silencedetect=n=-45dB:d=1.2,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
        "-f", "null", "-",
    ], capture_output=True, check=True)
    log = result.stderr.decode(errors="replace")
    cadence = re.search(r"VFR:[\d.]+\s*\((\d+)/(\d+)\)", log)
    loudness = re.search(r'\{\s*"input_i"[^}]+\}', log)
    if not cadence or not loudness:
        raise ValueError("Hasil vfrdet atau loudnorm tidak terbaca.")
    variable, regular = map(int, cadence.groups())
    decoded = variable + regular + 1
    loud = json.loads(loudness.group())

    def finite(value):
        return float(value) if math.isfinite(float(value)) else None

    info = {
        "video": video["codec_name"], "audio": audio["codec_name"],
        "canvas": [video["width"], video["height"]], "pixel_format": video["pix_fmt"],
        "pixel_aspect": video.get("sample_aspect_ratio", "1:1"),
        "fps": float(Fraction(video["avg_frame_rate"])), "irregular_intervals": variable,
        "frames": decoded, "sample_rate": int(audio["sample_rate"]),
        "video_s": float(video["duration"]), "audio_s": float(audio["duration"]),
        "video_start_s": float(video["start_time"]), "audio_start_s": float(audio["start_time"]),
        "container_s": float(probe["format"]["duration"]),
        "lufs": finite(loud["input_i"]), "dbtp": finite(loud["input_tp"]),
    }
    warnings = re.findall(r"(black_start|freeze_start|silence_start):\s*([-+.\deE]+)", log)
    sides = {n for i in edges for n in (i - 1, i) if n < decoded}
    indices = sorted(sides | set(range(0, decoded, fps)) | set(range(0, min(decoded, opening), step))
                     | ({frames - 1} if frames <= decoded else set()))
    return info, [f"{name} {value} s" for name, value in warnings], indices, result.stdout


def _sheets(folder, raw, indices, fps):
    size = 180 * 320 * 3
    if not indices or len(raw) != size * len(indices):
        raise ValueError("Jumlah cuplikan tidak cocok dengan frame yang didekode.")
    files = []
    for start in range(0, len(indices), 24):
        group = indices[start:start + 24]
        sheet = Image.new("RGB", (180 * min(6, len(group)), 342 * math.ceil(len(group) / 6)))
        draw = ImageDraw.Draw(sheet)
        for j, frame in enumerate(group):
            i = (start + j) * size
            tile = Image.frombytes("RGB", (180, 320), raw[i:i + size])
            x, y = 180 * (j % 6), 342 * (j // 6)
            sheet.paste(tile, (x, y))
            draw.text((x + 4, y + 324), f"{frame / fps:.3f} s   #{frame}", fill="white")
        name = f"frames-{len(files) + 1:02d}.jpg"
        sheet.save(folder / name, quality=90)
        files.append(name)
    return files


def _captions(plan, timeline):
    def key(word):
        # Keep signs, decimal separators, percentages and other plot-critical marks.
        return unicodedata.normalize("NFC", word.casefold()).replace("’", "'")
    expected = [key(w) for b in plan["blocks"] for w in b["text"].split()]
    cues = timeline["captions"]
    words = [c["text"].strip() for c in cues]
    if not expected or any(len(w.split()) != 1 for w in words) or list(map(key, words)) != expected:
        return False
    end = 0
    for cue in cues:
        if not max(0, end - 1e-6) <= cue["start"] < cue["end"] <= timeline["duration"] + 1e-6:
            return False
        if round(cue["start"] * plan["fps"]) >= round(cue["end"] * plan["fps"]):
            return False
        end = cue["end"]
    return True


def _timing(out, plan, timeline, report, checks):
    """Cross-check the timing files. They cannot attest to what was actually said."""
    cues, fps = timeline["captions"], plan["fps"]
    short = [i for i, c in enumerate(cues, 1)
             if round(c["end"] * fps) - round(c["start"] * fps) < 8]
    warnings = report["warnings"]
    if short:
        warnings.append(f"{len(short)} caption di bawah 8 frame, mulai kata ke-{short[0]}.")
    info = report["measurements"]
    info["short_caption_indices"] = short
    path = out / "words.json"
    if path.is_file() and cues:
        words = captions.validate(plan, json.loads(path.read_text(encoding="utf-8")))
        if len(words) != len(cues):
            raise ValueError("Jumlah waktu kata tidak sesuai caption.")
        error = max(abs(c["start"] - w["s"]) for c, w in zip(cues, words))
        info["max_caption_offset_s"] = round(error, 6)
        info["min_caption_frames"] = min(round(c["end"]*fps)-round(c["start"]*fps) for c in cues)
        info["wpm"] = round(len(words)*60/timeline["duration"], 2)
        offsets = [abs(s["start_frame"]/fps - words[s["trigger"]]["s"])
                   for s in plan.get("shots", [])[1:] if "trigger" in s]
        if offsets:
            info["max_cut_offset_s"] = round(max(offsets), 6)
            if max(offsets) > .15:
                warnings.append("Periksa transisi yang berjarak lebih dari 0,15 detik dari kata pemicu.")
        checks["Awal caption dalam ±0,15 detik dari words.json"] = error <= .150001
    else:
        warnings.append("Waktu kata belum tersedia untuk memeriksa awal caption.")
    audio = out / "audio-report.json"
    if audio.is_file() and cues:
        start = json.loads(audio.read_text(encoding="utf-8"))["blocks"][0]["audible_start_s"]
        if not math.isfinite(start):
            raise ValueError("Waktu awal narasi tidak valid.")
        info["voice_start_s"] = start
        if start >= .5:
            warnings.append(f"Narasi baru terdengar pada {start:.3f} detik.")
        if abs(cues[0]["start"] - start) > .150001:
            warnings.append("Caption pertama berselisih lebih dari 0,15 detik dari awal suara.")


_REVIEW = """## Tinjauan yang masih perlu dilakukan

- [ ] Buka seluruh lembar cuplikan. Pastikan aksi terbaca sejak awal dan hook terlihat sebelum 1,5 detik.
- [ ] Putar video bersuara. Pastikan narasi mulai sebelum 0,5 detik, kata utuh, musik tidak menutup suara, dan efek sesuai aksi.
- [ ] Periksa batas setiap blok dan perubahan grafik pada ukuran penuh. Cocokkan wajah, kostum, tangan, benda, jumlah tokoh, arah, angka dan warna status.
- [ ] Baca teks pada layar ponsel. Periksa area aman, kontras, posisi wajah dan ejaan. Cocokkan awal setiap kata dengan suara dalam ±0,15 detik.
- [ ] Tonton tanpa suara. Pastikan perubahan aturan terbaca, kejutan tidak bocor, akhir jelas dan transisi ke awal mulus.
- [ ] Selidiki setiap peringatan. Catat waktu, bukti, keputusan, hal yang belum diperiksa dan alasan jika tidak berlaku.

Simpan revisi sebagai versi baru dan ulangi semua pemeriksaan. Setelah dua putaran perbaikan lokal, laporkan kendala tersisa. Pastikan biaya generasi ulang diizinkan.
"""


def run_checks(movie: Path, plan: dict, timeline: dict, out: Path) -> dict:
    """Write qa/report.json, checks.md and contact sheets. Keep human QA pending."""
    folder = out / "qa"
    folder.mkdir(exist_ok=True)
    fps, frames = plan["fps"], plan["duration_frames"]
    target = frames / fps
    report = {"status": "fail", "manual_review": "pending", "warnings": [], "sheets": []}
    checks = {}
    try:
        checks["Kata dan urutan waktu caption"] = _captions(plan, timeline)
        edges = _boundaries(plan, timeline)
        # Bound the FFmpeg expression and thumbnail buffer on very dense overlays.
        sampled = edges if len(edges) <= 120 else [edges[i * (len(edges)-1) // 119] for i in range(120)]
        m, warnings, indices, raw = _measure(movie.resolve(), fps, frames, sampled)
        if len(sampled) < len(edges):
            warnings.append(f"Cuplikan memuat {len(sampled)} dari {len(edges)} batas blok, shot dan grafik.")
        report.update(measurements=m, warnings=warnings, sample_frames=indices)
        checks.update({
            "Dekode penuh H.264 dan AAC 48 kHz": m["video"] == "h264" and m["audio"] == "aac"
                and m["sample_rate"] == 48000,
            "Ukuran 9×16 dan piksel persegi yuv420p":
                m["canvas"] == timeline["canvas"] == [plan["width"], plan["height"]]
                and m["canvas"][0] * 16 == m["canvas"][1] * 9
                and m["pixel_aspect"] == "1:1" and m["pixel_format"] == "yuv420p",
            "FPS konstan dan jumlah frame": abs(m["fps"] - fps) < 0.001
                and fps == timeline["fps"] and m["irregular_intervals"] == 0 and m["frames"] == frames,
            "Durasi gambar dan suara": abs(timeline["duration"] - target) < 0.001
                and abs(m["video_s"] - target) < 1 / fps and abs(m["audio_s"] - target) <= 0.05
                and abs(m["container_s"] - target) <= 0.05,
            "Titik awal gambar dan suara": abs(m["video_start_s"]) < 1 / fps
                and abs(m["audio_start_s"]) <= .05,
            "Loudness −14 ±1 LUFS": m["lufs"] is not None and -15 <= m["lufs"] <= -13,
            "Puncak ≤ −1 dBTP": m["dbtp"] is not None and m["dbtp"] <= -1,
        })
        report["sheets"] = _sheets(folder, raw, indices, fps)
        _timing(out, plan, timeline, report, checks)
        if all(checks.values()):
            report["status"] = "pass"
    except (OSError, ValueError, KeyError, TypeError, IndexError, ZeroDivisionError,
            subprocess.CalledProcessError) as exc:
        detail = exc.stderr.decode(errors="replace")[-500:] if isinstance(exc, subprocess.CalledProcessError) else str(exc)
        report["error"] = detail
        checks["Pengukuran, waktu kata dan lembar cuplikan"] = False

    report["checks"] = checks
    (folder / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    lines = ["# DRAF · Pemeriksaan ekspor", "", "## Hasil teknis", ""]
    lines.extend(f"- {'Lulus' if ok else 'Gagal'} — {label}" for label, ok in checks.items())
    if "error" in report:
        lines.extend(["", "Rincian kesalahan", "", "~~~", report["error"], "~~~"])
    lines += ["", "Lihat pengukuran dalam `report.json`. Hasil teknis belum menilai cerita atau sinkronisasi dengan suara.", ""]
    lines.extend(f"- Tinjau {warning}" for warning in report["warnings"])
    lines += ["", _REVIEW]
    lines.extend(f"![Cuplikan]({name})\n" for name in report["sheets"])
    (folder / "checks.md").write_text("\n".join(lines), encoding="utf-8")
    return report
