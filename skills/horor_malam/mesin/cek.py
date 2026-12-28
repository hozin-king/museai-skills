# Cek SEBELUM render (cepat, tanpa Chrome):
# 1. Lafal TTS (bila faster-whisper dipakai) atau status penyelaras VAD-DP adaptif
# 2. QC Sinkronisasi Audio–Caption 8-titik terhadap gelombang VO asli (deteksi caption di hening, VO tanpa caption, jeda terjembatani, kecepatan baca tak wajar, selisih onset, overlap, overflow lebar)
# 3. Urutan & durasi bab/adegan + KEYS + ritme
# 4. Membuat gambar visual QC timeline: check/sync_timeline.png (WAJIB dilihat sebelum render!)
import os, sys, re, json, difflib

MESIN_DIR = os.path.dirname(os.path.abspath(__file__))
if MESIN_DIR not in sys.path:
    sys.path.insert(0, MESIN_DIR)
sys.path.insert(0, os.getcwd())

import config as CFG
import build
import sync_qc

wide = "--wide" in sys.argv
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
warn = []
bad = []

tr = json.load(open("transkrip.json", encoding="utf-8"))
sync_method = open(".sync_method", encoding="utf-8").read().strip() if os.path.exists(".sync_method") else "unknown"


def toklist(words):
    out = []
    for w in words:
        for p in w.replace("-", " ").split():
            n = norm(p).replace("nggak", "gak").replace("enggak", "gak")
            if n and not n.isdigit():
                out.append((p, n))
    return out


T1 = toklist(CFG.NASKAH.replace("*", "").split())
T2 = toklist([w[0].strip() for s in tr for w in s["words"] if w[0].strip()])
toks = [p for p, _ in T1]
wl = [p for p, _ in T2]
a = [n for _, n in T1]
b = [n for _, n in T2]

if sync_method.startswith("faster-whisper"):
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    print("== LAFAL TTS (faster-whisper vs naskah): kemiripan %.0f%%" % (sm.ratio() * 100))
    n_diff = 0
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        x = "".join(a[i1:i2])
        y = "".join(b[j1:j2])
        if x and y and difflib.SequenceMatcher(None, x, y).ratio() >= 0.72:
            continue
        n_diff += 1
        print("  %-8s naskah: %-30s suara: %s" % (op, " ".join(toks[i1:i2]) or "-", " ".join(wl[j1:j2]) or "-"))
    if n_diff == 0:
        print("  tidak ada selisih berarti")
    else:
        warn.append("%d selisih lafal TTS: periksa bagian itu; bila VO memang berbeda, ubah naskah di rencana.json agar cocok dengan ucapan" % n_diff)
    if sm.ratio() < 0.7:
        bad.append("kemiripan < 70%: naskah di rencana.json tidak sama dengan VO")
else:
    print("== METODE TIMING: %s (tanpa faster-whisper; memverifikasi sinkronisasi langsung terhadap gelombang VO)" % sync_method)

print("== DATA & RITME")
d = None
try:
    d = build.build_data()
    json.dump(d, open("data.json", "w", encoding="utf-8"), ensure_ascii=False)
    T = [h[0] for h in d["heads"] if h[1]] + [d["dur"]]
    gaps = [(round(T[i + 1] - T[i], 1), d["heads"][i][1]) for i in range(len(T) - 1)]
    LIM = getattr(CFG, "RITME", 8.0)
    print("  durasi %.1f dtk | %d bab | %d subtitle | %d kata naskah" % (d["dur"], len(gaps), len(d["subs"]), len(toks)))
    # Cek urutan bab & durasi minimum
    if os.path.exists("rencana.json"):
        rj = json.load(open("rencana.json", encoding="utf-8"))
        A = d["at"]
        prev_t = -1.0
        for i, bab in enumerate(rj.get("bab", [])):
            t_b = 0.0 if i == 0 or not bab.get("mulai") else A.get(bab["mulai"], 0.0)
            if i > 0 and t_b <= prev_t + 0.05:
                bad.append("urutan bab #%d ('%s' @ %.2fs) terbalik / bertumpuk dengan bab sebelumnya (%.2fs)" % (i + 1, bab.get("mulai", ""), t_b, prev_t))
            elif i > 0 and t_b - prev_t < 2.2:
                warn.append("bab #%d terlalu singkat (%.1f dtk)" % (i, t_b - prev_t))
            prev_t = t_b
except SystemExit as e:
    bad.append("KEYS: " + str(e))

print("== QC SINKRONISASI AUDIO vs CAPTION (PRA-RENDER)")
if d is not None:
    vo = d.get("vo_path") or build.find_audio("vo")
    if not vo or not os.path.exists(vo):
        bad.append("file VO tidak ditemukan untuk QC sinkronisasi")
    else:
        vad = sync_qc.analyze_vo_vad(vo)
        pen_start = None
        if os.path.exists("rencana.json"):
            rj = json.load(open("rencana.json", encoding="utf-8"))
            pen = rj.get("penutup")
            if pen and pen.get("saat") and pen["saat"] in d["at"]:
                pen_start = d["at"][pen["saat"]] - 0.2

        # Fungsi ukur lebar piksel subtitle (font Montserrat 700, size 50)
        width_fn = None
        try:
            from PIL import ImageFont
            fp = os.path.join(os.path.dirname(MESIN_DIR), "font", "Montserrat-VF.ttf")
            if os.path.exists(fp):
                f_sub = ImageFont.truetype(fp, 50)
                try:
                    f_sub.set_variation_by_axes([700])
                except Exception:
                    pass
                width_fn = lambda txt: float(f_sub.getlength(txt))
        except Exception:
            pass

        subs_std = sync_qc.subs_from_data(d)
        res = sync_qc.audit_sync(subs_std, vad, lead=build.LEAD, pen_start=pen_start, max_px=940, width_fn=width_fn)
        print("  Skor sinkronisasi : %.0f%% | %d subtitle | %d span VO (ambang %.0f/%.0f dB) | %.2f kata/dtk ucap" %
              (res["score"], res["n_subs"], res["n_spans"], vad["th_lo"], vad["th_hi"], res["spoken_wps"]))
        print("  Caption di hening : %d | VO tanpa caption: %d | Jeda terjembatani: %d | Kecepatan outlier: %d" %
              (res["silent_cnt"], res["uncap_cnt"], res["straddle_cnt"], res["outlier_cnt"]))
        print("  Selisih onset VO  : rata-rata %.3f dtk | maks %.3f dtk" % (res["mean_onset"], res["max_onset"]))

        for m in res["bad"]:
            bad.append("SYNC: " + m)
        for m in res["warn"]:
            warn.append("SYNC: " + m)

        tl_path = os.path.join(os.getcwd(), "check", "sync_timeline.png")
        sync_qc.render_sync_timeline(subs_std, vad, res, tl_path, lead=build.LEAD, title=getattr(CFG, "TITLE", ""), method=sync_method)
        print("  Timeline QC visual:", tl_path)

print()
for w in warn:
    print("PERINGATAN:", w)
for x in bad:
    print("GAGAL:", x)
print("HASIL:", "SIAP RENDER (cek check/still.png & check/sync_timeline.png)" if not bad else "PERBAIKI DULU (%d masalah)" % len(bad))
sys.exit(1 if bad else 0)
