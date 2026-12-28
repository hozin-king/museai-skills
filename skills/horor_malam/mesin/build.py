# Mesin build Gufron-Web (Pillow + ffmpeg, tanpa Chrome). Turunan Gufron\templates_terang\build.py.
# Folder proyek (--dir, default folder sekarang) berisi: config.py (sama persis dengan Gufron: TITLE, NASKAH, KEYS, heads, stamps, sfx),
#   scenes.py (adegan: SC=[(waktu, fn(c,t,D))]), file suara (VO) .wav/.mp3/.m4a, opsional musik, folder sfx, gambar.
#   python build.py transkrip | html | cek | still 3 9.5 ... | preview 0 8 | audio | render [--workers N] [--from a --to b] | status | qc
import os, sys, re, json, math, wave, subprocess, shutil, difflib, importlib, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sync_qc
arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
DIR = os.path.abspath(arg("--dir", os.getcwd())); sys.path.insert(0, DIR); os.chdir(DIR)
OUTDIR = os.path.join(DIR, "hasil"); FR = os.path.join(DIR, "frames")
LEAD, FPS, SR = 0.1, 30, 48000
def _cfg():
    import config as CFG; return CFG
def find_audio(kind):
    ex = {".wav", ".mp3", ".m4a", ".aac", ".ogg", ".flac"}
    pool = []
    for d in (DIR, os.path.join(DIR, "input"), os.path.join(DIR, "upload")):
        if os.path.isdir(d): pool += [os.path.join(d, f) for f in sorted(os.listdir(d)) if os.path.splitext(f)[1].lower() in ex]
    if kind == "vo":
        if arg("--vo"): return os.path.abspath(arg("--vo"))
        c = [p for p in pool if re.search(r"voice|suara|vo\b|narasi|vo_|vo-", os.path.basename(p), re.I) and not re.search(r"musik|music|bgm|backsound", os.path.basename(p), re.I)]
        return (c or [p for p in pool if not re.search(r"musik|music|bgm|backsound|sfx|mix\.wav", os.path.basename(p), re.I)] or [None])[0]
    if kind == "music":
        if arg("--music"): return os.path.abspath(arg("--music"))
        CFG = _cfg(); m = getattr(CFG, "MUSIC", None)
        if m and os.path.exists(m): return m
        c = [p for p in pool if re.search(r"musik|music|bgm|backsound|latar", os.path.basename(p), re.I)]
        return c[0] if c else None
def norm(s): return re.sub(r"[^a-z0-9]", "", s.lower())

# ---------- transkrip (whisper+VAD bila ada, kalau tidak: VAD adaptif + penyelarasan DP suku kata) ----------
def dec(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)
def make_transkrip():
    vo = find_audio("vo"); assert vo, "file suara (VO) tidak ditemukan; taruh di folder proyek atau --vo"
    vad = sync_qc.analyze_vo_vad(vo)
    try:
        if os.environ.get("MP_NO_WHISPER"): raise ImportError("MP_NO_WHISPER")
        from faster_whisper import WhisperModel
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", vo, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
        a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
        segs, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(a, language="id", word_timestamps=True, beam_size=5)
        out = [{"s": round(s.start, 2), "e": round(s.end, 2), "text": s.text.strip(), "words": [[w.word.strip(), round(w.start, 2), round(w.end, 2)] for w in s.words]} for s in segs]
        out = sync_qc.refine_whisper_with_vad(out, vad)
        meth = "faster-whisper+vad (timing per kata + pangkas hening VAD)"
        sync_tag = "faster-whisper+vad"
    except Exception as e:
        CFG = _cfg(); toks = CFG.NASKAH.replace("*", "").split()
        words = sync_qc.align_phrases_to_spans(toks, vad["spans"])
        out = [{"s": words[0][1], "e": words[-1][2], "text": " ".join(toks), "words": words}]
        meth = "VAD-DP adaptif (%d span suara, ambang %.0f/%.0f dB; whisper tidak tersedia: %s)" % (len(vad["spans"]), vad["th_lo"], vad["th_hi"], type(e).__name__)
        sync_tag = "vad-dp-aligner"
    json.dump(out, open("transkrip.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(".sync_method", "w", encoding="utf-8").write(sync_tag)
    print("transkrip:", meth, "|", sum(len(s["words"]) for s in out), "kata"); return meth

# ---------- timing & data (sama dengan Gufron) ----------
def words_tr(TR):
    WL = []
    for s in TR:
        for w in s["words"]:
            txt = w[0].strip()
            if not txt: continue
            if WL and txt[0] in "'-." and not txt[:1].isalnum(): WL[-1]["w"] += txt; WL[-1]["e"] = w[2]; continue
            WL.append({"w": txt, "s": w[1], "e": w[2]})
    return WL
def timing(CFG, TR):
    toks = CFG.NASKAH.split(); WL = words_tr(TR); a = [norm(x) for x in toks]; b = [norm(w["w"]) for w in WL]; tim = [None] * len(toks)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            for k in range(i2 - i1): tim[i1 + k] = (WL[j1 + k]["s"], WL[j1 + k]["e"])
        elif i2 > i1:
            s0 = WL[j1]["s"] if j2 > j1 else (WL[j1 - 1]["e"] if j1 > 0 else 0); e0 = WL[j2 - 1]["e"] if j2 > j1 else (WL[j1]["s"] if j1 < len(WL) else s0 + 0.3)
            L = [max(1, len(norm(x))) for x in toks[i1:i2]]; acc = s0
            for k, l in enumerate(L): d = (e0 - s0) * l / sum(L); tim[i1 + k] = (acc, acc + d); acc += d
    return toks, [(s + LEAD, e + LEAD) for s, e in tim]
def find(toks, phrase):
    q = [norm(x) for x in phrase.split()]; n = [norm(x) for x in toks]
    for i in range(len(n) - len(q) + 1):
        if n[i:i + len(q)] == q: return i
    raise SystemExit("frasa tidak ada: " + phrase)
def _apply_koreksi(toks, tim, koreksi):
    """Terapkan koreksi_waktu opsional dari rencana.json: {'frasa': [mulai, akhir]} atau {'frasa': geser_detik}."""
    if not koreksi:
        return tim
    tim = list(tim)
    for phrase, val in koreksi.items():
        idx = find(toks, phrase)
        n_w = len(phrase.split())
        if isinstance(val, (int, float)):
            for k in range(idx, min(len(tim), idx + n_w)):
                tim[k] = (max(0.0, tim[k][0] + float(val)), max(0.05, tim[k][1] + float(val)))
        elif isinstance(val, (list, tuple)) and len(val) == 2:
            t0, t1 = float(val[0]), float(val[1])
            ww = [sync_qc.phon_weight(toks[k]) for k in range(idx, min(len(tim), idx + n_w))]
            wc = np.concatenate([[0.0], np.cumsum(ww)]); wt = max(1e-6, float(wc[-1]))
            for j, k in enumerate(range(idx, min(len(tim), idx + n_w))):
                tim[k] = (t0 + (t1 - t0) * wc[j] / wt, t0 + (t1 - t0) * wc[j + 1] / wt)
    return tim
def build_data():
    CFG = _cfg(); TR = json.load(open("transkrip.json", encoding="utf-8")); VO_END = max(w[2] for s in TR for w in s["words"])
    vo_p = find_audio("vo")
    if vo_p and os.path.exists(vo_p):
        try:
            vo_dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", vo_p], capture_output=True, text=True).stdout)
            VO_END = max(VO_END, vo_dur)
        except Exception:
            pass
    DUR = round(VO_END + LEAD + 0.9, 1)
    if VO_END > 300.5: print('DITOLAK: VO %.1f menit. Horor Malam gratis membuat video sampai 5 menit. Pendekkan naskahnya.' % (VO_END / 60)); sys.exit(1)
    toks, tim = timing(CFG, TR)
    if os.path.exists("rencana.json"):
        rj = json.load(open("rencana.json", encoding="utf-8"))
        tim = _apply_koreksi(toks, tim, rj.get("koreksi_waktu"))
    A = {k: round(tim[find(toks, p)][0], 3) for k, p in CFG.KEYS.items()}; A["end"] = round(tim[-1][1], 3)
    subs = sync_qc.chunk_subtitles(toks, tim, max_chars=22, pause_break=0.30)
    S = []
    for c in subs:
        words = []
        for k, i in enumerate(c):
            raw = toks[i]; key = "*" in raw; w = raw.replace("*", "")
            if k == len(c) - 1 and not w.endswith("...") and not w.endswith("…"): w = re.sub(r"[.,:]$", "", w)
            else: w = w.rstrip(":")
            words.append([w, round(tim[i][0], 3), 1 if key else 0])
        ws, we = round(tim[c[0]][0], 3), round(tim[c[-1]][1], 3)
        S.append({"s": round(max(0.0, ws - 0.04), 3), "e": round(we + 0.18, 3), "ws": ws, "we": we, "w": words})
    for k in range(len(S) - 1): S[k]["e"] = min(S[k]["e"], S[k + 1]["s"])
    if S: S[-1]["e"] = min(DUR, round(S[-1]["we"] + 0.35, 3))
    sync_method = open(".sync_method", encoding="utf-8").read().strip() if os.path.exists(".sync_method") else "unknown"
    d = {"dur": DUR, "subs": S, "at": A, "heads": CFG.heads(A, DUR), "stamps": CFG.stamps(A, DUR), "sync_method": sync_method, "vo_path": vo_p or ""}
    d.update(getattr(CFG, "extra", lambda A: {})(A)); return d

# ---------- render frame (Pillow) ----------
_G = {}
def _init():
    if "D" in _G: return
    import mpweb; D = json.load(open("data.json", encoding="utf-8")); sc = importlib.import_module("scenes")
    if hasattr(sc, "setup"): sc.setup(D, DIR)
    _G.update(D=D, sc=sc, mp=mpweb, SC=sc.scenes(D) if hasattr(sc, "scenes") else sc.SC)
def frame_image(t):
    _init(); return _G["mp"].run_scenes(t, _G["SC"], _G["D"]).out()
def _worker(i):
    p = os.path.join(FR, "%05d.jpg" % i)
    if not os.path.exists(p):
        frame_image(i / FPS).save(p + ".tmp", "JPEG", quality=93, subsampling=0); os.replace(p + ".tmp", p)
    return i
def sheet(times, out):
    from PIL import Image
    ims = [frame_image(t) for t in times]; kw, kh = (640, 360) if ims[0].width > ims[0].height else (360, 640); ims = [im.resize((kw, kh)) for im in ims]; cols = min(4, len(ims)); rows = (len(ims) + cols - 1) // cols
    sh = Image.new("RGB", (cols * (kw + 4), rows * (kh + 4)), "white")
    for i, im in enumerate(ims): sh.paste(im, ((i % cols) * (kw + 4), (i // cols) * (kh + 4)))
    os.makedirs(os.path.dirname(out), exist_ok=True); sh.save(out)

# ---------- audio ----------
def rms_db(x): return 20 * math.log10(max(1e-9, float(np.sqrt(np.mean(x.astype(np.float64) ** 2)))))
def sfx_dirs(): return [os.path.join(DIR, "sfx"), os.path.join(DIR, "input"), os.path.join(DIR, "upload"), os.path.join(os.path.dirname(HERE), "assets", "audio"), os.path.join(os.path.dirname(HERE), "assets", "sfx"), DIR]
def _synth_drone(n):
    """Ambience horor orisinal 100% bebas lisensi (sub-bass drone + angin malam + denting piano minor jauh)."""
    t = np.arange(n, dtype=np.float32) / SR
    rng = np.random.default_rng(13)
    # 1. Sub-bass dark drone (55 Hz + 82.4 Hz + minor tension)
    lfo1 = 0.65 + 0.35 * np.sin(2 * math.pi * 0.11 * t)
    lfo2 = 0.5 + 0.5 * np.sin(2 * math.pi * 0.07 * t + 1.2)
    drone = (0.42 * np.sin(2 * math.pi * 55.0 * t + 0.28 * np.sin(2 * math.pi * 0.21 * t))
             + 0.25 * np.sin(2 * math.pi * 82.41 * t) * lfo1
             + 0.13 * np.sin(2 * math.pi * 116.54 * t) * lfo2)
    # 2. Filtered eerie night wind
    wn = rng.standard_normal(n).astype(np.float32)
    k = 130
    cs = np.concatenate([[0.0], np.cumsum(wn, dtype=np.float64)])
    wind = ((cs[k:] - cs[:-k]) / k).astype(np.float32)
    wind = np.pad(wind, (0, n - len(wind)))
    wind = wind / max(1e-6, np.abs(wind).max()) * (0.20 + 0.11 * np.sin(2 * math.pi * 0.16 * t))
    # 3. Sparse haunting minor piano notes (A minor / D minor / E minor distant reverberant plucks)
    piano = np.zeros(n, dtype=np.float32)
    notes = [(0.8, 220.0), (4.6, 261.63), (8.9, 246.94), (13.4, 196.0), (18.2, 220.0), (23.0, 233.08)]
    dur_s = n / SR
    cyc = 27.5
    for rep in range(int(dur_s // cyc) + 1):
        for off, freq in notes:
            st = rep * cyc + off
            if st >= dur_s - 0.5: continue
            a = int(st * SR); ln = min(int(4.2 * SR), n - a)
            dt = np.arange(ln, dtype=np.float32) / SR
            env = np.exp(-dt * 1.15) * (1.0 - np.exp(-dt * 45.0))
            tone = (0.65 * np.sin(2 * math.pi * freq * dt)
                    + 0.25 * np.sin(2 * math.pi * freq * 2.0 * dt) * np.exp(-dt * 2.2)
                    + 0.10 * np.sin(2 * math.pi * freq * 3.0 * dt) * np.exp(-dt * 3.5))
            piano[a:a + ln] += (tone * env * 0.34).astype(np.float32)
    # Simple stereo delay tail for haunted room reverb feel
    d1 = int(0.28 * SR); d2 = int(0.51 * SR)
    pL = piano + 0.35 * np.pad(piano[:-d1], (d1, 0))
    pR = piano + 0.35 * np.pad(piano[:-d2], (d2, 0))
    L = drone * 0.62 + wind * 0.78 + pL * 0.65
    R = drone * 0.62 + np.roll(wind, 2400) * 0.78 + pR * 0.65
    st_arr = np.stack([L, R], axis=1).astype(np.float32)
    return st_arr / max(1e-6, np.abs(st_arr).max())
def _synth_sfx(kind):
    """SFX horor orisinal 100% bebas lisensi (impact, detak, derit, shutter, jam, whoosh)."""
    k = kind.lower()
    if re.search(r"detak|heart|jantung", k):
        n = int(1.6 * SR); t = np.arange(n, dtype=np.float32) / SR
        y = np.zeros(n, np.float32)
        for o, f0, amp in ((0.0, 58, 1.0), (0.24, 48, 0.75), (0.85, 58, 0.9), (1.09, 48, 0.65)):
            m = (t >= o) & (t < o + 0.22); dt = t[m] - o
            y[m] += amp * np.sin(2 * math.pi * f0 * dt) * np.exp(-dt * 18)
        return np.stack([y, y], axis=1)
    if re.search(r"shutter|kamera|klik", k):
        n = int(0.24 * SR); rng = np.random.default_rng(19)
        t = np.arange(n, dtype=np.float32) / SR
        y = (rng.standard_normal(n).astype(np.float32) * np.exp(-t * 45)
             + 0.7 * rng.standard_normal(n).astype(np.float32) * np.where(t > 0.06, np.exp(-(t - 0.06) * 55), 0.0))
        return np.stack([y, y], axis=1)
    if re.search(r"jam|clock|tick", k):
        n = int(3.2 * SR); t = np.arange(n, dtype=np.float32) / SR
        y = np.zeros(n, np.float32)
        for o, f0 in ((0.0, 1450), (0.8, 1180), (1.6, 1450), (2.4, 1180)):
            m = (t >= o) & (t < o + 0.05); dt = t[m] - o
            y[m] += np.sin(2 * math.pi * f0 * dt) * np.exp(-dt * 95)
        return np.stack([y, y], axis=1)
    if re.search(r"derit|creak|pintu|kedip|flick", k):
        n = int(0.85 * SR); t = np.arange(n, dtype=np.float32) / SR
        f_creak = 260 + 180 * np.sin(2 * math.pi * 2.1 * t) + 55 * np.sin(2 * math.pi * 17 * t)
        ph = 2 * math.pi * np.cumsum(f_creak) / SR
        env = np.sin(math.pi * t / 0.85) ** 1.2
        y = (0.55 * np.sin(ph) + 0.3 * np.sin(ph * 2.02)) * env
        return np.stack([y, y], axis=1)
    if re.search(r"whoosh|angin|swish|sweep|transisi", k):
        n = int(0.9 * SR); rng = np.random.default_rng(21)
        t = np.arange(n, dtype=np.float32) / SR
        wn = rng.standard_normal(n).astype(np.float32)
        cs = np.concatenate([[0.0], np.cumsum(wn, dtype=np.float64)])
        y = ((cs[40:] - cs[:-40]) / 40).astype(np.float32); y = np.pad(y, (0, n - len(y)))
        env = np.sin(math.pi * t / 0.9) ** 1.5
        y = y / max(1e-6, np.abs(y).max()) * env
        return np.stack([y, np.roll(y, 400)], axis=1)
    # default: horror impact / boom / eerie dissonant sting
    n = int(2.2 * SR); t = np.arange(n, dtype=np.float32) / SR
    rng = np.random.default_rng(31)
    freq = 95 * np.exp(-t * 2.2) + 32
    ph = 2 * math.pi * np.cumsum(freq) / SR
    boom = np.sin(ph) * np.exp(-t * 2.1)
    eerie = 0.28 * np.sin(2 * math.pi * 622.25 * t) * np.exp(-t * 1.4) + 0.22 * np.sin(2 * math.pi * 659.25 * t) * np.exp(-t * 1.6)
    noise = rng.standard_normal(n).astype(np.float32) * 0.25 * np.exp(-t * 9)
    y = (boom + eerie + noise).astype(np.float32)
    y = y / max(1e-6, np.abs(y).max())
    return np.stack([y, y], axis=1)
def make_audio(d, DUR):
    CFG = _cfg(); NS = int(round(DUR * SR)); n = NS; out = np.zeros((n, 2), np.float32); vo = dec(find_audio("vo")).copy()
    act = np.abs(vo).max(1) > 0.01; vo = vo * 10 ** ((-18.5 - rms_db(vo[act])) / 20); o = int(LEAD * SR); k = min(len(vo), n - o); out[o:o + k] += vo[:k]
    env = np.zeros(n, np.float32); env[o:o + k] = 1; w = SR // 3; cs = np.concatenate([[0], np.cumsum(env, dtype=np.float64)]); idx = np.arange(n)
    env = ((cs[np.clip(idx + w // 2, 0, n)] - cs[np.clip(idx - w // 2, 0, n)]) / w).astype(np.float32)
    mp = find_audio("music")
    if mp:
        m = dec(mp)
        while len(m) < n: m = np.concatenate([m, m])
        m = m[:n] * 10 ** ((-20 - rms_db(m[:n])) / 20)
    else:
        print("INFO: memakai musik piano horor + ambience orisinal bawaan mesin (bebas lisensi)")
        m = _synth_drone(n); m = m * 10 ** ((-20 - rms_db(m)) / 20)
    g = np.ones(n, np.float32); g[:SR // 3] = np.linspace(0.5, 1, SR // 3); g[-SR:] = np.linspace(1, 0, SR)
    out += m * ((10 ** ((-9.5 + (-5.5) * env) / 20)) * g)[:, None]
    miss = []
    def fx(name, t, gdb, dur=None):
        p = name if os.path.isabs(name) and os.path.exists(name) else next((os.path.join(x, name) for x in sfx_dirs() if os.path.exists(os.path.join(x, os.path.basename(name)))), None)
        if p is None:
            if name.startswith("synth:"): y = _synth_sfx(name[6:])
            else: miss.append(name); return
        else:
            p = p if os.path.exists(p) else os.path.join(os.path.dirname(p), os.path.basename(name)); y = dec(p)
        y = y / max(1e-6, np.abs(y).max())
        if dur: y = y[:int(dur * SR)].copy(); f = min(len(y), SR // 4); y[-f:] *= np.linspace(1, 0, f)[:, None]
        a = int(max(0, t) * SR); k = min(len(y), n - a)
        if k > 0: out[a:a + k] += y[:k] * 10 ** (gdb / 20)
    CFG.sfx(d["at"], fx, os.path.join(DIR, "sfx"), os.path.join(DIR, "sfx"))
    if miss: print("PERINGATAN: SFX tidak ada, dilewati:", ", ".join(sorted(set(miss))))
    pk = np.abs(out).max(); out = out / pk * 0.95 if pk > 0.95 else out; p = os.path.join(DIR, "mix.wav")
    with wave.open(p, "wb") as wv: wv.setnchannels(2); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
    return p
def lufs(p):
    o = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", p, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1])
def fmt(x): ms = int(round(x * 1000)); return "%02d:%02d:%02d,%03d" % (ms // 3600000, ms // 60000 % 60, ms // 1000 % 60, ms % 1000)

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "transkrip": make_transkrip(); sys.exit()
    d = build_data(); DUR = d["dur"]; NF = int(round(DUR * FPS)); json.dump(d, open("data.json", "w", encoding="utf-8"), ensure_ascii=False)
    if mode == "html": print("ok dur", DUR, "| frame", NF, "| subtitle", len(d["subs"])); print(json.dumps(d["at"]))
    elif mode == "cek":
        sys.argv = [sys.argv[0]]; exec(open(os.path.join(HERE, "cek.py"), encoding="utf-8").read())
    elif mode == "still":
        ts = [float(a) for a in sys.argv[2:] if re.match(r"^[\d.]+$", a)]; sheet(ts, os.path.join(DIR, "check", "still.png")); print("ok check/still.png")
    elif mode == "preview":
        a, b = float(sys.argv[2]), float(sys.argv[3]); pv = os.path.join(DIR, "check", "pv"); shutil.rmtree(pv, ignore_errors=True); os.makedirs(pv)
        for i, f in enumerate(range(int(a * FPS), min(NF, int(b * FPS)))): frame_image(f / FPS).resize((540, 960)).save(os.path.join(pv, "p%05d.jpg" % i), quality=85)
        o = os.path.join(DIR, "check", "preview.mp4"); subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", os.path.join(pv, "p%05d.jpg"), "-c:v", "libx264", "-crf", "24", "-pix_fmt", "yuv420p", o], check=True); print("ok", o)
    elif mode == "audio": print("mix", make_audio(d, DUR), lufs(os.path.join(DIR, "mix.wav")))
    elif mode == "status":
        have = len([f for f in os.listdir(FR) if f.endswith(".jpg")]) if os.path.isdir(FR) else 0; print("frame %d / %d (%.0f%%)" % (have, NF, have / NF * 100))
    elif mode == "render":
        import multiprocessing as mpx
        wk = int(arg("--workers", max(1, (os.cpu_count() or 2) - 1))); os.makedirs(FR, exist_ok=True)
        fa, fb = int(arg("--from", 0)), min(NF, int(arg("--to", NF))); todo = [i for i in range(fa, fb) if not os.path.exists(os.path.join(FR, "%05d.jpg" % i))]
        print("frame perlu dibuat: %d (pekerja %d)" % (len(todo), wk), flush=True); t0 = time.time(); done = 0
        if todo:
            with mpx.Pool(wk) as pool:
                for i in pool.imap_unordered(_worker, todo, chunksize=4):
                    done += 1
                    if done % 60 == 0: print("  %d/%d  (%.1f frame/dtk)" % (done, len(todo), done / (time.time() - t0)), flush=True)
        miss = [f for f in range(NF) if not os.path.exists(os.path.join(FR, "%05d.jpg" % f))]
        if miss: print("BELUM LENGKAP: %d frame lagi (jalankan render lagi, atur --from/--to per potongan)" % len(miss)); sys.exit(2)
        mix = make_audio(d, DUR); gain = -14.0 - lufs(mix); os.makedirs(OUTDIR, exist_ok=True); out = os.path.join(OUTDIR, _cfg().TITLE + ".mp4")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", os.path.join(FR, "%05d.jpg"), "-i", mix, "-filter_complex", "[1:a]volume=%.2fdB,alimiter=limit=0.72:level=false[a]" % gain,
                        "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS), "-frames:v", str(NF), "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(DUR), "-movflags", "+faststart", out], check=True)
        with open(os.path.join(OUTDIR, "subtitle.srt"), "w", encoding="utf-8") as f:
            for i, s in enumerate(d["subs"], 1): f.write("%d\n%s --> %s\n%s\n\n" % (i, fmt(s["s"]), fmt(s["e"]), " ".join(w[0] for w in s["w"])))
        print("selesai", out, flush=True)
    elif mode == "thumb":   # build.py thumb <detik> "baris1|baris2" KATA [y]  -> hasil/<TITLE> TB.png
        _init(); a = [x for x in sys.argv[2:] if not x.startswith("--dir")]
        if "--dir" in sys.argv: a = [x for x in a if x != arg("--dir")]
        t, lines, key = float(a[0]), a[1].split("|"), a[2]; yy = int(a[3]) if len(a) > 3 else 760
        mp = _G["mp"]; c = mp.run_scenes(t, _G["SC"], _G["D"], ov=False); mp.thumbnail(c, lines, key, yy)
        os.makedirs(OUTDIR, exist_ok=True); out = os.path.join(OUTDIR, _cfg().TITLE + " TB.png"); c.out().save(out); print("ok", out)
    elif mode == "qc":
        mp4 = os.path.join(OUTDIR, _cfg().TITLE + ".mp4"); sys.argv = ["qc.py", mp4] + (["--wide"] if json.load(open("rencana.json", encoding="utf-8")).get("ukuran") == "lebar" else []); exec(open(os.path.join(HERE, "qc.py"), encoding="utf-8").read())

