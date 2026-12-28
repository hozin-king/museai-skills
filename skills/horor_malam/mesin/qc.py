# QC otomatis hasil render Horor Malam (teknis MP4 + sinkronisasi audio–caption + lembar verifikasi visual).
#   python qc.py "hasil/Judul.mp4" [--wide]
# Cek: ffprobe (durasi, fps 30/1, resolusi, jumlah frame = durasi x 30), loudness (-14 LUFS, peak <= -1 dBFS),
# frame hitam, frame beku, hening tak sengaja, file pendamping (srt, caption),
# QC sinkronisasi subtitle.srt vs gelombang suara VO asli, lalu contact sheet:
#   check/qc_sheet.png, check/qc_last.png, dan check/qc_sync.png (WAJIB dilihat sendiri!).
import os, sys, re, json, subprocess, math

MESIN_DIR = os.path.dirname(os.path.abspath(__file__))
if MESIN_DIR not in sys.path:
    sys.path.insert(0, MESIN_DIR)
import sync_qc

mp4 = sys.argv[1]
wide = "--wide" in sys.argv
W, H = (1920, 1080) if wide else (1080, 1920)
out_dir = os.path.dirname(os.path.abspath(mp4))
chk = os.path.join(os.getcwd(), "check")
os.makedirs(chk, exist_ok=True)
bad = []
ok = lambda m: print("  OK    " + m)
gagal = lambda m: (print("  GAGAL " + m), bad.append(m))


def ff(args):
    return subprocess.run(["ffmpeg", "-hide_banner", "-nostats"] + args, capture_output=True, text=True).stderr


def probe(args):
    return subprocess.run(["ffprobe", "-v", "error"] + args, capture_output=True, text=True).stdout.strip()


print("== QC", os.path.basename(mp4))
dur = float(probe(["-show_entries", "format=duration", "-of", "csv=p=0", mp4]))
v = json.loads(probe(["-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate,avg_frame_rate,codec_name,pix_fmt", "-of", "json", mp4]))["streams"][0]
a = probe(["-select_streams", "a:0", "-show_entries", "stream=codec_name,sample_rate", "-of", "csv=p=0", mp4])
nfr = int(probe(["-count_frames", "-select_streams", "v:0", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", mp4]))
print("  durasi %.3f dtk | %dx%d | %s | %s | audio %s | frame %d" % (dur, v["width"], v["height"], v["r_frame_rate"], v["codec_name"], a, nfr))
(ok if (v["width"], v["height"]) == (W, H) else gagal)("resolusi %dx%d" % (W, H))
(ok if v["r_frame_rate"] == "30/1" and v["avg_frame_rate"] == "30/1" else gagal)("30/1 fps (CFR)")
(ok if v["codec_name"] == "h264" and v["pix_fmt"] in ("yuv420p", "yuvj420p") and a.startswith("aac") else gagal)("H.264 yuv420p + AAC")
(ok if abs(nfr - round(dur * 30)) <= 1 else gagal)("jumlah frame %d = durasi x 30 (%d)" % (nfr, round(dur * 30)))
if not wide:
    (ok if dur <= 180 else gagal)("durasi Shorts <= 3 menit")
(ok if dur <= 303 else gagal)("durasi <= 5 menit (batas versi gratis)")

e = ff(["-i", mp4, "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"])
I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
P = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)
P = float(P[-1]) if P else -99
(ok if abs(I + 14) <= 1.0 else gagal)("loudness %.1f LUFS (target -14 +-1)" % I)
(ok if P <= -1.0 else gagal)("true peak %.1f dBFS (maks -1)" % P)

e = ff(["-i", mp4, "-vf", "blackdetect=d=0.1:pix_th=0.05", "-an", "-f", "null", "-"])
bl = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", e)
(ok if not bl else gagal)("frame hitam: " + (", ".join("%s-%s" % b for b in bl) if bl else "tidak ada"))
e = ff(["-i", mp4, "-vf", "freezedetect=n=-60dB:d=2.5", "-an", "-f", "null", "-"])
fz = re.findall(r"freeze_start: ([\d.]+)", e)
(ok if not fz else gagal)("frame beku > 2,5 dtk: " + (", ".join(fz) + " dtk" if fz else "tidak ada") + " (aturan: tak ada visual diam > 2,5 dtk)")
e = ff(["-i", mp4, "-af", "silencedetect=noise=-50dB:d=0.5", "-vn", "-f", "null", "-"])
sl = re.findall(r"silence_start: ([\d.]+)", e)
(ok if not sl else gagal)("hening tak sengaja: " + (", ".join(sl) + " dtk" if sl else "tidak ada"))

for f in ["subtitle.srt", "caption.txt"]:
    (ok if os.path.exists(os.path.join(out_dir, f)) else gagal)("file pendamping " + f)

# ---------- QC SINKRONISASI AUDIO vs CAPTION (PASCA-RENDER) ----------
srt_path = os.path.join(out_dir, "subtitle.srt")
data_path = os.path.join(os.getcwd(), "data.json")
vo_path = None
pen_start = None
data_subs_cnt = None
if os.path.exists(data_path):
    D = json.load(open(data_path, encoding="utf-8"))
    vo_path = D.get("vo_path") or None
    data_subs_cnt = len(D.get("subs", []))
    if os.path.exists("rencana.json"):
        rj = json.load(open("rencana.json", encoding="utf-8"))
        pen = rj.get("penutup")
        if pen and pen.get("saat") and pen["saat"] in D.get("at", {}):
            pen_start = D["at"][pen["saat"]] - 0.2

if not vo_path or not os.path.exists(vo_path):
    try:
        import build as _b
        vo_path = _b.find_audio("vo")
    except Exception:
        vo_path = None

if os.path.exists(srt_path) and vo_path and os.path.exists(vo_path):
    print("== QC SINKRONISASI AUDIO vs CAPTION (FINAL MP4)")
    vad = sync_qc.analyze_vo_vad(vo_path)
    srt_subs = sync_qc.parse_srt(srt_path)
    # Cek konsistensi jumlah & batas akhir SRT terhadap durasi MP4
    if data_subs_cnt is not None:
        (ok if len(srt_subs) == data_subs_cnt else gagal)("jumlah baris SRT (%d) = data.json (%d)" % (len(srt_subs), data_subs_cnt))
    last_end = srt_subs[-1]["e"] if srt_subs else 0.0
    (ok if last_end <= dur + 0.15 else gagal)("akhir subtitle (%.2fs) <= durasi MP4 (%.2fs)" % (last_end, dur))

    # Gunakan ws/we dari data.json bila cocok panjangnya, agar evaluasi inti kata presisi
    if os.path.exists(data_path):
        D = json.load(open(data_path, encoding="utf-8"))
        dsubs = sync_qc.subs_from_data(D)
        if len(dsubs) == len(srt_subs):
            for k in range(len(srt_subs)):
                srt_subs[k]["ws"] = dsubs[k]["ws"]
                srt_subs[k]["we"] = dsubs[k]["we"]

    res = sync_qc.audit_sync(srt_subs, vad, lead=0.1, pen_start=pen_start)
    (ok if not res["bad"] else gagal)(
        "sinkronisasi audio–caption: skor %.0f%% | hening=%d | tanpa_caption=%d | onset_rata2=%.2fs (maks %.2fs)" %
        (res["score"], res["silent_cnt"], res["uncap_cnt"], res["mean_onset"], res["max_onset"])
    )
    for m in res["bad"][:6]:
        print("        - " + m)
    for m in res["warn"][:4]:
        print("  WARN  " + m)

    sync_sheet = os.path.join(chk, "qc_sync.png")
    sync_qc.render_mp4_sync_sheet(mp4, srt_path, vad, sync_sheet, lead=0.1, pen_start=pen_start)
    print("  lembar verifikasi caption MP4:", sync_sheet)
else:
    print("  WARN  QC sinkronisasi dilewati (file VO atau subtitle.srt tidak ditemukan)")

fps_sheet = "fps=1/2,scale=270:-1" if not wide else "fps=1/3,scale=480:-1"
rows = max(1, math.ceil(dur / (2 if not wide else 3) / 8))
sheet = os.path.join(chk, "qc_sheet.png")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp4, "-vf", fps_sheet + ",tile=8x%d" % rows, "-frames:v", "1", sheet])
last = os.path.join(chk, "qc_last.png")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "%.2f" % (dur - 0.15), "-i", mp4, "-frames:v", "1", last])
print("  contact sheet:", sheet, "\n  frame terakhir:", last)
print("\nHASIL:", "LOLOS otomatis (tinggal cek visual qc_sheet.png & qc_sync.png)" if not bad else "ADA %d MASALAH -> perbaiki lalu render ulang" % len(bad))
sys.exit(1 if bad else 0)
