# jalan.py — satu pintu untuk semua langkah. Jalankan dari mana saja:
#   python <skill>/mesin/jalan.py cek    --dir <folder_proyek>     # cek lingkungan + transkrip VO + QC sinkronisasi audio-caption + check/still.png & check/sync_timeline.png
#   python <skill>/mesin/jalan.py render --dir <folder_proyek> [--batas 240] [--cepat]
#        render bisa dilanjutkan: kalau berhenti karena --batas, jalankan perintah yang sama lagi sampai muncul "SELESAI".
#        setelah semua frame jadi: mix audio, MP4, subtitle.srt, caption.txt, thumbnail, QC teknis + QC sinkronisasi MP4, salin ke /mnt/user-data/outputs (bila ada).
#   python <skill>/mesin/jalan.py qc     --dir <folder_proyek>     # jalankan ulang QC pasca-render saja tanpa render ulang frame
# Folder proyek berisi: rencana.json, file VO (vo.*), opsional musik.* (backsound), sfx/ (efek suara), gambar.
import os, sys, json, subprocess, shutil, time, hashlib, signal
HERE = os.path.dirname(os.path.abspath(__file__))
arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
MODE = sys.argv[1] if len(sys.argv) > 1 else "cek"
DIR = os.path.abspath(arg("--dir", os.getcwd()))
PY = sys.executable
if "--halus" in sys.argv: os.environ["MP_SS"] = "2"

def run(args, timeout=None, quiet=False):
    p = subprocess.run([PY, os.path.join(HERE, "build.py")] + args + ["--dir", DIR], capture_output=True, text=True, timeout=timeout)
    if not quiet: print((p.stdout + p.stderr).strip())
    return p

def shims():
    # build.py / cek.py mengimpor config & scenes dari folder proyek -> arahkan ke rencana.py
    for f, body in (("config.py", "from rencana import *\n"), ("scenes.py", "from rencana import scenes, setup\n")):
        p = os.path.join(DIR, f)
        if not os.path.exists(p) or open(p, encoding="utf-8").read() != body: open(p, "w", encoding="utf-8").write(body)

def rhash():
    h = hashlib.md5(open(os.path.join(DIR, "rencana.json"), "rb").read()).hexdigest()
    return h

def _vo_sig():
    ex = {".wav", ".mp3", ".m4a", ".aac", ".ogg", ".flac"}
    for f in sorted(os.listdir(DIR)):
        if os.path.splitext(f)[1].lower() in ex and not f.lower().startswith(("musik", "music", "bgm", "backsound", "mix")):
            p = os.path.join(DIR, f); st = os.stat(p)
            return "%s:%d:%d" % (f, st.st_size, int(st.st_mtime))
    return "no-vo"

def cek():
    print("== LINGKUNGAN")
    ok = shutil.which("ffmpeg") is not None
    print("  ffmpeg:", "ada" if ok else "TIDAK ADA")
    try:
        import PIL, numpy; print("  Pillow + numpy: ada")
    except ImportError:
        print("  memasang pillow numpy ..."); subprocess.run([PY, "-m", "pip", "install", "-q", "pillow", "numpy"])
    try:
        import faster_whisper; print("  faster-whisper: ada (timing per kata + pangkas hening VAD)")
    except ImportError: print("  faster-whisper: tidak ada -> memakai penyelaras VAD-DP adaptif (suku kata + gelombang VO)")
    print("  CPU:", os.cpu_count())
    if not ok: print("GAGAL: ffmpeg tidak ada"); sys.exit(1)
    assert os.path.exists(os.path.join(DIR, "rencana.json")), "rencana.json belum ada di " + DIR
    from_vo = _vo_sig().split(":")[0]
    if from_vo != "no-vo":
        pj = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(DIR, from_vo)], capture_output=True, text=True).stdout or 0)
        if pj > 300.5: print("DITOLAK: VO %.1f menit. Horor Malam gratis membuat video sampai 5 menit. Pendekkan naskahnya." % (pj / 60)); sys.exit(1)
    shims()
    tr = os.path.join(DIR, "transkrip.json"); stamp = os.path.join(DIR, ".naskah.md5")
    rj = json.load(open(os.path.join(DIR, "rencana.json"), encoding="utf-8"))
    sig = rj["naskah"] + "|" + _vo_sig()
    nh = hashlib.md5(sig.encode("utf-8")).hexdigest()
    if not os.path.exists(tr) or not os.path.exists(stamp) or open(stamp).read() != nh:
        print("== TRANSKRIP & PENYELARASAN VO"); p = run(["transkrip"]);
        if p.returncode: sys.exit(1)
        open(stamp, "w").write(nh)
    print("== CEK NASKAH / QC SINKRONISASI AUDIO–CAPTION / RITME"); p = run(["cek"])
    if p.returncode: print("\nPERBAIKI rencana.json / VO lalu jalankan 'cek' lagi."); sys.exit(1)
    d = json.load(open(os.path.join(DIR, "data.json"), encoding="utf-8")); A = d["at"]
    import importlib; sys.path.insert(0, HERE); os.chdir(DIR); R = json.load(open("rencana.json", encoding="utf-8"))
    ts = []
    for i, sc in enumerate(R["bab"]):
        t0 = 0 if i == 0 or not sc.get("mulai") else A[sc["mulai"]]
        t1 = A[R["bab"][i + 1]["mulai"]] if i + 1 < len(R["bab"]) and R["bab"][i + 1].get("mulai") else d["dur"]
        ts += [round(t0 + (t1 - t0) * .35, 1), round(t0 + (t1 - t0) * .85, 1)]
    ts.append(round(d["dur"] - .5, 1)); ts = sorted(set(max(.2, x) for x in ts))[:24]
    print("== CONTOH GAMBAR"); run(["still"] + [str(x) for x in ts])
    open(os.path.join(DIR, ".rencana.md5"), "w").write(rhash())
    print("\nTAHAP CEK SELESAI. Durasi %.1f dtk. WAJIB BUKA DAN PERIKSA:\n  1) %s (visual & posisi teks)\n  2) %s (sinkronisasi gelombang VO vs setiap baris caption)\nPerbaiki rencana.json bila perlu, lalu jalankan 'render'." % (d["dur"], os.path.join(DIR, "check", "still.png"), os.path.join(DIR, "check", "sync_timeline.png")))

def render():
    shims()
    if not os.path.exists(os.path.join(DIR, "data.json")): print("Jalankan 'cek' dulu."); sys.exit(1)
    mark = os.path.join(DIR, ".rencana.md5"); fr = os.path.join(DIR, "frames")
    if os.path.exists(mark) and open(mark).read() != rhash():
        print("rencana.json berubah sejak 'cek' -> jalankan 'cek' lagi dulu."); sys.exit(1)
    rmark = os.path.join(DIR, ".render.md5")
    if os.path.isdir(fr) and (not os.path.exists(rmark) or open(rmark).read() != rhash()):
        shutil.rmtree(fr); print("frame lama dihapus (rencana berubah)")
    open(rmark, "w").write(rhash())
    batas = float(arg("--batas", 0)) or None; wk = arg("--workers", str(os.cpu_count() or 2))
    t0 = time.time(); print("== RENDER (pekerja %s%s)" % (wk, ", batas %ds" % batas if batas else ""), flush=True)
    cmd = [PY, os.path.join(HERE, "build.py"), "render", "--workers", wk, "--dir", DIR]
    kw = dict(start_new_session=True) if os.name != "nt" else dict(creationflags=subprocess.CREATE_NEW_PROCESS_GROUP)
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, **kw)
    try:
        out, _ = p.communicate(timeout=batas)
    except subprocess.TimeoutExpired:
        if os.name != "nt": os.killpg(p.pid, signal.SIGKILL)
        else: subprocess.run(["taskkill", "/F", "/T", "/PID", str(p.pid)], capture_output=True)
        p.communicate()
        have = len([f for f in os.listdir(fr) if f.endswith(".jpg")]) if os.path.isdir(fr) else 0
        NF = int(round(json.load(open(os.path.join(DIR, "data.json"), encoding="utf-8"))["dur"] * 30))
        print("LANJUT: %d / %d frame (%.0f%%) dalam %.0f dtk. Jalankan perintah yang sama lagi." % (have, NF, have / NF * 100, time.time() - t0)); sys.exit(3)
    print(out.strip()[-1500:])
    if p.returncode: print("LANJUT: render belum lengkap, jalankan lagi."); sys.exit(3)
    akhir()

def akhir():
    os.chdir(DIR); R = json.load(open("rencana.json", encoding="utf-8")); sys.path.insert(0, HERE)
    import rencana; title = rencana.TITLE; hasil = os.path.join(DIR, "hasil"); os.makedirs(hasil, exist_ok=True)
    u = R.get("unggah", {})
    lines = ["JUDUL: " + u.get("judul", R["judul"]), "", "DESKRIPSI:", u.get("deskripsi", "")]
    if u.get("sumber"): lines += ["", "Sumber: " + "; ".join(u["sumber"])]
    open(os.path.join(hasil, "caption.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    th = R.get("thumbnail")
    if th: print("== THUMBNAIL"); run(["thumb", str(th["detik"]), th["teks"], th["kunci"], str(th.get("y", 760))])
    print("== QC"); q = run(["qc"])
    out = "/mnt/user-data/outputs"
    if os.path.isdir(out):
        for f in os.listdir(hasil): shutil.copy(os.path.join(hasil, f), out)
        print("disalin ke", out)
    print("\nSELESAI." if q.returncode == 0 else "\nSELESAI DENGAN CATATAN QC (lihat di atas; WAJIB perbaiki bila QC sinkronisasi gagal!).",
          "Buka check/qc_sheet.png, check/qc_last.png, DAN check/qc_sync.png sebelum kirim hasil ke user:", hasil)

def qc_only():
    shims()
    print("== QC PASCA-RENDER"); q = run(["qc"])
    sys.exit(q.returncode)

if MODE == "cek": cek()
elif MODE == "render": render()
elif MODE == "akhir": akhir()
elif MODE == "qc": qc_only()
else: print(__doc__ or "mode: cek | render | akhir | qc")
