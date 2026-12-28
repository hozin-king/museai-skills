# sync_qc.py — Penyelaras Audio–Teks Adaptif (VAD + DP Suku Kata) & QC Sinkronisasi Audio–Caption
# Digunakan oleh build.py, cek.py (QC pra-render), dan qc.py (QC pasca-render).
import os, re, math, json, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

LEAD_DEFAULT = 0.1
HERE = os.path.dirname(os.path.abspath(__file__))
FONT_MAIN = os.path.join(os.path.dirname(HERE), "font", "Montserrat-VF.ttf")


def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def phon_weight(word):
    """Perkiraan bobot durasi ucap relatif untuk kata Bahasa Indonesia (berbasis suku kata)."""
    w = norm(word)
    if not w:
        return 0.5
    syl = len(re.findall(r"[aiueo]+", w))
    if syl == 0:
        syl = max(1, len(w) // 2)
    # Kata ulang bertanda hubung (apa-apa, tiba-tiba, diam-diam) punya jeda mikro
    hyph = 0.25 * word.count("-")
    return syl * 1.0 + len(w) * 0.14 + hyph


def analyze_vo_vad(vo_path, sr=16000):
    """Deteksi aktivitas suara (VAD) adaptif dengan histeresis langsung dari gelombang PCM VO."""
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", vo_path, "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"],
        capture_output=True, check=True,
    ).stdout
    y = np.frombuffer(raw, np.float32)
    if len(y) == 0:
        return {"spans": [], "dur": 0.0, "db": np.zeros(1, np.float32), "act": np.zeros(1, bool), "hop": 0.01, "th_lo": -40.0, "th_hi": -34.0}
    dur = len(y) / sr
    win = int(0.025 * sr)
    hop = int(0.010 * sr)
    n_fr = max(1, (len(y) - win) // hop + 1)
    idx = np.arange(n_fr)[:, None] * hop + np.arange(win)[None, :]
    idx = np.clip(idx, 0, len(y) - 1)
    rms = np.sqrt(np.mean(y[idx] ** 2, axis=1) + 1e-12)
    db = 20.0 * np.log10(rms)

    # Ambang adaptif berdasarkan lantai derau (p15) dan level bicara (p90)
    p15 = float(np.percentile(db, 15))
    p90 = float(np.percentile(db, 90))
    th_hi = min(max(p15 + 12.0, p90 - 22.0), -24.0)
    th_lo = min(max(p15 + 7.0, p90 - 28.0), th_hi - 4.0)

    # Override opsional lewat env (jika VO sangat berisik/pelan)
    if os.environ.get("MP_VAD_DB"):
        th_hi = float(os.environ["MP_VAD_DB"])
        th_lo = th_hi - 5.0

    act = np.zeros(n_fr, dtype=bool)
    on = False
    for i in range(n_fr):
        if not on and db[i] >= th_hi:
            on = True
        elif on and db[i] < th_lo:
            on = False
        act[i] = on

    # Lebarkan tepi 30ms agar konsonan awal/akhir lembut (p/t/k/s/h) tidak terpotong
    pad_f = 3
    act_pad = act.copy()
    for i in range(n_fr):
        if act[i]:
            act_pad[max(0, i - pad_f):min(n_fr, i + pad_f + 1)] = True

    spans = []
    i = 0
    while i < n_fr:
        if act_pad[i]:
            j = i
            while j < n_fr and act_pad[j]:
                j += 1
            spans.append([i * hop / sr, min(dur, (j * hop + win) / sr)])
            i = j
        else:
            i += 1

    # Gabung jeda mikro < 0.14s (penutupan konsonan letup)
    merged = []
    for a, b in spans:
        if merged and a - merged[-1][1] < 0.14:
            merged[-1][1] = b
        else:
            merged.append([a, b])

    # Buang klik/derau singkat < 0.08s
    merged = [(round(a, 3), round(b, 3)) for a, b in merged if b - a >= 0.08]
    return {
        "spans": merged,
        "dur": round(dur, 3),
        "db": db,
        "act": act_pad,
        "hop": hop / sr,
        "th_lo": round(th_lo, 1),
        "th_hi": round(th_hi, 1),
    }


def split_phrases(toks):
    """Pecah token menjadi frasa berdasarkan tanda baca (termasuk elipsis Unicode … dan em-dash —)."""
    phrases, cur = [], []
    for i, w in enumerate(toks):
        cur.append(i)
        clean = w.replace("*", "")
        if re.search(r"(\.\.\.|…|[.?!—])$", clean):
            brk = 2
        elif re.search(r"[,;:]$", clean):
            brk = 1
        else:
            brk = 0
        if brk > 0:
            phrases.append((cur, brk))
            cur = []
    if cur:
        phrases.append((cur, 0))
    return phrases


def _distribute_words_in_spans(toks, tok_idxs, seg_spans):
    """Distribusikan kata ke dalam seg_spans tanpa pernah memotong satu kata melintasi jeda hening."""
    n_w = len(tok_idxs)
    r = len(seg_spans)
    ww = [phon_weight(toks[idx]) for idx in tok_idxs]
    wc = np.concatenate([[0.0], np.cumsum(ww)])
    wt = max(1e-6, float(wc[-1]))

    if r == 1 or n_w < r:
        # 1 span (atau kata lebih sedikit dari span): sebar proporsional di dalam span aktif
        sp_lens = [b - a for a, b in seg_spans]
        sp_cum = np.concatenate([[0.0], np.cumsum(sp_lens)])
        seg_spoken = float(sp_cum[-1])

        def rt_start(s):
            k = min(max(int(np.searchsorted(sp_cum, s, side="right")) - 1, 0), r - 1)
            return seg_spans[k][0] + min(max(0.0, s - sp_cum[k]), sp_lens[k])

        def rt_end(s):
            k = min(max(int(np.searchsorted(sp_cum, s, side="left")) - 1, 0), r - 1)
            return seg_spans[k][0] + min(max(0.0, s - sp_cum[k]), sp_lens[k])

        out = []
        for k, idx in enumerate(tok_idxs):
            a = rt_start(seg_spoken * wc[k] / wt)
            b = rt_end(seg_spoken * wc[k + 1] / wt)
            if b < a + 0.05:
                b = min(seg_spans[-1][1], a + 0.05)
            out.append([toks[idx], round(float(a), 3), round(float(max(b, a + 0.04)), 3)])
        return out

    # Multi-span dengan n_w >= r: cari batas kata optimal untuk tiap span (DP kecil)
    # sehingga jeda antar-span selalu jatuh DI ANTARA dua kata, bukan di tengah kata!
    sp_lens = [b - a for a, b in seg_spans]
    sp_tot = max(1e-6, sum(sp_lens))
    INF = 1e18
    dp = np.full((r + 1, n_w + 1), INF)
    bt = {}
    dp[0, 0] = 0.0
    for j in range(r):
        target_frac = sp_lens[j] / sp_tot
        for a in range(j, n_w - (r - j) + 1):
            v = dp[j, a]
            if v >= INF:
                continue
            for b in range(a + 1, n_w - (r - j - 1) + 1):
                w_frac = (wc[b] - wc[a]) / wt
                cost = v + abs(math.log((w_frac + 0.04) / (target_frac + 0.04))) ** 2
                if cost < dp[j + 1, b]:
                    dp[j + 1, b] = cost
                    bt[(j + 1, b)] = a
    cuts = [n_w]
    cur_b = n_w
    for j in range(r, 0, -1):
        cur_b = bt[(j, cur_b)]
        cuts.append(cur_b)
    cuts.reverse()

    out = []
    for j in range(r):
        a0, b0 = seg_spans[j]
        sub_idxs = tok_idxs[cuts[j]:cuts[j + 1]]
        sw = [phon_weight(toks[idx]) for idx in sub_idxs]
        sc = np.concatenate([[0.0], np.cumsum(sw)])
        st = max(1e-6, float(sc[-1]))
        dur_j = b0 - a0
        for k, idx in enumerate(sub_idxs):
            ta = a0 + dur_j * sc[k] / st
            tb = a0 + dur_j * sc[k + 1] / st
            out.append([toks[idx], round(float(ta), 3), round(float(max(tb, ta + 0.04)), 3)])
    return out


def align_phrases_to_spans(toks, spans):
    """Penyelaras Segmental DP: mencocokkan frasa naskah ke span suara VAD berdasarkan durasi suku kata & jeda."""
    phrases = split_phrases(toks)
    N, M = len(phrases), len(spans)
    if M == 0 or N == 0:
        return [[w, round(i * 0.4, 3), round((i + 1) * 0.4, 3)] for i, w in enumerate(toks)]

    p_weights = [sum(phon_weight(toks[i]) for i in ph[0]) for ph in phrases]
    p_brks = [ph[1] for ph in phrases]
    s_durs = [b - a for a, b in spans]
    gaps = [spans[m + 1][0] - spans[m][1] for m in range(M - 1)]

    cum_w = np.concatenate([[0.0], np.cumsum(p_weights)])
    cum_d = np.concatenate([[0.0], np.cumsum(s_durs)])
    W_tot, D_tot = max(1e-6, float(cum_w[-1])), max(1e-6, float(cum_d[-1]))
    R_avg = D_tot / W_tot

    MAX_P = max(6, math.ceil(N / max(1, M)) + 3)
    MAX_S = max(6, math.ceil(M / max(1, N)) + 3)
    INF = 1e18
    dp = np.full((N + 1, M + 1), INF)
    bt = {}
    dp[0, 0] = 0.0

    for i in range(N):
        for m in range(M):
            v = dp[i, m]
            if v >= INF:
                continue
            for di in range(1, min(MAX_P, N - i) + 1):
                for dm in range(1, min(MAX_S, M - m) + 1):
                    if di > 1 and dm > 1 and (di > 2 or dm > 2):
                        continue
                    ni, nm = i + di, m + dm
                    w_seg = cum_w[ni] - cum_w[i]
                    d_seg = cum_d[nm] - cum_d[m]
                    exp_d = w_seg * R_avg

                    # 1. Kecocokan durasi segmen vs bobot suku kata
                    log_ratio = abs(math.log((d_seg + 0.18) / (exp_d + 0.18)))
                    dur_cost = (log_ratio ** 2) * 3.8 + abs(d_seg - exp_d) * 0.45

                    # 2. Penalti menelan jeda hening di dalam 1 frasa (jeda besar sangat mahal)
                    gap_pen = sum(0.35 + (gaps[gm] ** 1.6) * 2.2 for gm in range(m, nm - 1))

                    # 3. Penalti melewati tanda baca di dalam 1 span
                    punc_pen = sum(1.35 if p_brks[pi] == 2 else 0.45 for pi in range(i, ni - 1))

                    # 4. Kecocokan kekuatan jeda pada batas akhir kelompok
                    bnd_cost = 0.0
                    if ni < N and nm < M:
                        g_end = gaps[nm - 1]
                        if p_brks[ni - 1] == 2 and g_end < 0.30:
                            bnd_cost += 0.55
                        elif p_brks[ni - 1] == 1 and g_end > 1.8:
                            bnd_cost += 0.15

                    # 5. Jangkar progres global lembut untuk memecah seri
                    prog_diff = abs((cum_w[ni] / W_tot) - (cum_d[nm] / D_tot))
                    anchor_cost = (prog_diff ** 2) * 4.0

                    c = v + dur_cost + gap_pen + punc_pen + bnd_cost + anchor_cost
                    if c < dp[ni, nm]:
                        dp[ni, nm] = c
                        bt[(ni, nm)] = (i, m)

    if dp[N, M] >= INF:
        segs = [(0, N, 0, M)]
    else:
        segs, cur = [], (N, M)
        while cur != (0, 0):
            prev = bt[cur]
            segs.append((prev[0], cur[0], prev[1], cur[1]))
            cur = prev
        segs.reverse()

    words = []
    for i0, i1, m0, m1 in segs:
        tok_idxs = [idx for pi in range(i0, i1) for idx in phrases[pi][0]]
        words.extend(_distribute_words_in_spans(toks, tok_idxs, spans[m0:m1]))
    return words


def refine_whisper_with_vad(tr_out, vad):
    """Pangkas hening mati di awal/akhir timestamp kata hasil Whisper menggunakan VAD gelombang suara."""
    act = vad["act"]
    hop = vad["hop"]
    n_fr = len(act)
    if n_fr <= 1:
        return tr_out
    for seg in tr_out:
        for w in seg.get("words", []):
            s, e = float(w[1]), float(w[2])
            if e - s < 0.25:
                continue
            i0 = max(0, int(math.floor(s / hop)))
            i1 = min(n_fr, int(math.ceil(e / hop)))
            if i1 <= i0:
                continue
            nz = np.where(act[i0:i1])[0]
            if len(nz) > 0:
                # Jika satu kata Whisper menelan jeda hening panjang (> 0.30s) di tengahnya,
                # ambil segmen aktif terakhir/utama (menghindari kata meluber ke ujung kalimat sebelumnya)
                runs = []
                r0 = int(nz[0])
                prev = r0
                for idx_v in nz[1:]:
                    iv = int(idx_v)
                    if iv - prev > int(0.30 / hop):
                        runs.append((r0, prev + 1))
                        r0 = iv
                    prev = iv
                runs.append((r0, prev + 1))
                if len(runs) > 1:
                    # Pilih segmen terakhir jika cukup panjang (>= 0.10s), karena Whisper biasanya menempelkan onset ke akhir kata sebelumnya
                    best_r = runs[-1] if (runs[-1][1] - runs[-1][0]) * hop >= 0.10 else max(runs, key=lambda x: x[1] - x[0])
                    w[1] = round((i0 + best_r[0]) * hop, 2)
                    w[2] = round((i0 + best_r[1]) * hop, 2)
                else:
                    new_s = (i0 + int(nz[0])) * hop
                    new_e = (i0 + int(nz[-1]) + 1) * hop
                    # Hanya pangkas jika ada hening mati yang jelas (> 0.12s) dan masih menyisakan durasi ucap valid
                    if new_s - s > 0.12 and new_e - new_s >= 0.08:
                        w[1] = round(new_s, 2)
                    if e - new_e > 0.15 and new_e - w[1] >= 0.08:
                        w[2] = round(new_e, 2)
        if seg.get("words"):
            seg["s"] = seg["words"][0][1]
            seg["e"] = seg["words"][-1][2]
    return tr_out


def chunk_subtitles(toks, tim, max_chars=22, pause_break=0.30):
    """Bagi token menjadi potongan subtitle seimbang: tidak pernah melintasi tanda baca atau jeda >= 0.30 dtk."""
    clauses, cur = [], []
    for i, w in enumerate(toks):
        cur.append(i)
        clean = w.replace("*", "")
        has_punc = bool(re.search(r"(\.\.\.|…|[.,?!;:—])$", clean))
        has_pause = (i + 1 < len(toks)) and (tim[i + 1][0] - tim[i][1] >= pause_break)
        if has_punc or has_pause:
            clauses.append(cur)
            cur = []
    if cur:
        clauses.append(cur)

    subs = []
    for cl_idxs in clauses:
        full_txt = " ".join(toks[j].replace("*", "") for j in cl_idxs)
        if len(full_txt) <= max_chars or len(cl_idxs) <= 1:
            subs.append(cl_idxs)
            continue
        n = len(cl_idxs)
        lens = [len(toks[j].replace("*", "")) for j in cl_idxs]
        INF = 1e9
        dp = [INF] * (n + 1)
        bt = [0] * (n + 1)
        dp[0] = 0.0
        for a in range(n):
            if dp[a] >= INF:
                continue
            acc = 0
            for b in range(a + 1, n + 1):
                acc += lens[b - 1] + (1 if b > a + 1 else 0)
                if b > a + 1 and acc > max_chars + 4:
                    break
                cnt = b - a
                cost = 1.0 + (2.4 if cnt == 1 and n >= 3 else 0.0) + ((acc - 16) / 10.0) ** 2
                if acc > max_chars:
                    cost += (acc - max_chars) * 1.5
                if dp[a] + cost < dp[b]:
                    dp[b] = dp[a] + cost
                    bt[b] = a
        parts = []
        cur_b = n
        while cur_b > 0:
            cur_a = bt[cur_b]
            parts.append(cl_idxs[cur_a:cur_b])
            cur_b = cur_a
        parts.reverse()
        subs.extend(parts)
    return subs


def parse_srt(srt_path):
    """Baca file .srt menjadi daftar {s, e, ws, we, text}."""
    txt = open(srt_path, encoding="utf-8").read()

    def _pt(s):
        h, m, sec = s.replace(",", ".").split(":")
        return int(h) * 3600 + int(m) * 60 + float(sec)

    out = []
    for blk in re.split(r"\n\s*\n", txt.strip()):
        ls = [x.strip() for x in blk.strip().splitlines() if x.strip()]
        if len(ls) >= 3 and "-->" in ls[1]:
            t0, t1 = [_pt(x.strip()) for x in ls[1].split("-->")]
            out.append({"s": t0, "e": t1, "ws": t0 + 0.04, "we": max(t0 + 0.1, t1 - 0.15), "text": " ".join(ls[2:])})
    return out


def subs_from_data(D):
    """Konversi D['subs'] dari data.json menjadi format standar untuk audit_sync."""
    out = []
    for s in D.get("subs", []):
        txt = " ".join(w[0] for w in s["w"])
        ws = s.get("ws", s["w"][0][1] if s["w"] else s["s"])
        we = s.get("we", max(ws + 0.1, s["e"] - 0.15))
        out.append({"s": float(s["s"]), "e": float(s["e"]), "ws": float(ws), "we": float(we), "text": txt})
    return out


def audit_sync(subs_list, vad, lead=LEAD_DEFAULT, pen_start=None, max_px=940, width_fn=None):
    """Audit 8-titik sinkronisasi audio VO vs caption."""
    act = vad["act"]
    hop = vad["hop"]
    spans_v = [(a + lead, b + lead) for a, b in vad["spans"]]
    total_voiced = sum(b - a for a, b in spans_v)

    def voiced_frac(t0, t1):
        i0 = max(0, int(math.floor((t0 - lead) / hop)))
        i1 = min(len(act), int(math.ceil((t1 - lead) / hop)))
        if i1 <= i0:
            return 0.0
        return float(np.mean(act[i0:i1]))

    def max_internal_silence(t0, t1):
        i0 = max(0, int(math.floor((t0 - lead) / hop)))
        i1 = min(len(act), int(math.ceil((t1 - lead) / hop)))
        if i1 <= i0:
            return 0.0
        seg = act[i0:i1]
        nz = np.where(seg)[0]
        if len(nz) < 2:
            return 0.0
        core = seg[nz[0]:nz[-1] + 1]
        best = cur = 0
        for v in core:
            if not v:
                cur += 1
                if cur > best:
                    best = cur
            else:
                cur = 0
        return best * hop

    bad, warn = [], []
    rates = []
    rows = []

    # 1. Cek kecepatan baca global (deteksi VO salah file / terpotong)
    tot_words = sum(len(s["text"].split()) for s in subs_list)
    spoken_wps = tot_words / max(0.5, total_voiced)
    if total_voiced < 2.0:
        bad.append("VO hampir tidak memiliki suara aktif (< 2 dtk)")
    elif spoken_wps > 5.0 or spoken_wps < 0.7:
        bad.append("Durasi suara VO tidak cocok dengan panjang naskah (%.2f kata/dtk ucap; wajar 1.0–4.5)" % spoken_wps)

    # 2. Audit tiap baris subtitle
    overlap_cnt = 0
    overflow_cnt = 0
    for k, s in enumerate(subs_list):
        t0, t1 = s["s"], s["e"]
        c0 = max(t0, s.get("ws", t0 + 0.04))
        c1 = min(t1, max(c0 + 0.08, s.get("we", t1 - 0.15)))
        if k > 0 and t0 < subs_list[k - 1]["e"] - 0.02:
            overlap_cnt += 1
            bad.append("Sub #%d (%.2fs) bertumpuk dengan Sub #%d (akhir %.2fs)" % (k + 1, t0, k, subs_list[k - 1]["e"]))
        if width_fn is not None:
            px = width_fn(s["text"])
            if px > max_px:
                overflow_cnt += 1
                bad.append("Sub #%d '%s' terlalu lebar (%.0f px > %d px)" % (k + 1, s["text"], px, max_px))

        vf = voiced_frac(c0, c1)
        mis = max_internal_silence(c0, c1)
        pw = sum(phon_weight(w) for w in s["text"].split())
        vdur = max(0.06, (c1 - c0) * max(vf, 0.15))
        rate = pw / vdur
        rates.append(rate)
        rows.append({"idx": k + 1, "s": t0, "e": t1, "ws": c0, "we": c1, "vf": vf, "mis": mis, "rate": rate, "text": s["text"], "flag": None})

    med_rate = float(np.median(rates)) if rates else 1.0
    silent_cnt = straddle_cnt = outlier_cnt = 0
    for r in rows:
        if r["vf"] < 0.30:
            silent_cnt += 1
            r["flag"] = "SILENT"
            bad.append("Sub #%d (%.2f–%.2fs) '%s' muncul saat VO HENING (suara %.0f%%)" % (r["idx"], r["s"], r["e"], r["text"], r["vf"] * 100))
        elif r["mis"] >= 0.55:
            straddle_cnt += 1
            r["flag"] = "STRADDLE"
            warn.append("Sub #%d (%.2f–%.2fs) '%s' menjembatani jeda hening %.2f dtk" % (r["idx"], r["s"], r["e"], r["text"], r["mis"]))
        elif (r["we"] - r["ws"]) >= 0.35 and (r["rate"] > med_rate * 2.5 or r["rate"] < med_rate * 0.35):
            outlier_cnt += 1
            r["flag"] = "RATE"
            warn.append("Sub #%d (%.2f–%.2fs) '%s' kecepatan baca tak wajar (%.2fx median)" % (r["idx"], r["s"], r["e"], r["text"], r["rate"] / med_rate))

    if straddle_cnt >= 3:
        bad.append("%d subtitle menjembatani jeda hening panjang (>= 0.55 dtk) — indikasi caption meleset dari jeda suara" % straddle_cnt)
    if outlier_cnt >= max(3, int(len(rows) * 0.12)):
        bad.append("%d subtitle punya kecepatan baca tak wajar — indikasi pergeseran timing" % outlier_cnt)

    # 3. Cek span suara VO yang tidak punya caption (uncaptioned speech)
    uncap_cnt = 0
    for sa, sb in spans_v:
        if sb - sa < 0.45:
            continue
        if pen_start is not None and sa >= pen_start - 0.15:
            continue
        cov = sum(max(0.0, min(sb, s["e"]) - max(sa, s["s"])) for s in subs_list)
        if cov / (sb - sa) < 0.50:
            uncap_cnt += 1
            bad.append("VO bersuara di %.2f–%.2fs (%.2f dtk) tetapi caption hanya menutup %.0f%%" % (sa, sb, sb - sa, cov / (sb - sa) * 100))

    # 4. Cek akurasi onset pada setiap frasa yang mulai setelah jeda >= 0.30 dtk
    onset_errs = []
    for k, r in enumerate(rows):
        if k == 0 or (r["s"] - rows[k - 1]["e"] >= 0.25):
            dists = [abs(r["ws"] - sa) for sa, _ in spans_v]
            if dists:
                onset_errs.append(min(dists))
    mean_onset = float(np.mean(onset_errs)) if onset_errs else 0.0
    max_onset = float(np.max(onset_errs)) if onset_errs else 0.0
    if max_onset > 0.65:
        bad.append("Selisih onset terbesar %.2f dtk (> 0.65 dtk) antara awal suara VO dan caption" % max_onset)
    elif mean_onset > 0.30:
        bad.append("Rata-rata selisih onset %.2f dtk (> 0.30 dtk) — caption kurang sinkron dengan VO" % mean_onset)

    # 5. Skor sinkronisasi 0–100
    n_tot = max(1, len(rows))
    score = 100.0
    score -= (silent_cnt / n_tot) * 90.0 + silent_cnt * 8.0
    score -= uncap_cnt * 12.0
    score -= straddle_cnt * 4.5
    score -= outlier_cnt * 3.5
    score -= overlap_cnt * 10.0 + overflow_cnt * 8.0
    score -= min(25.0, mean_onset * 45.0 + max(0.0, max_onset - 0.25) * 15.0)
    score = max(0.0, min(100.0, round(score, 1)))
    if score < 80.0 and not bad:
        bad.append("Skor sinkronisasi audio–caption %.0f%% (< 80%%)" % score)

    return {
        "score": score,
        "n_subs": len(rows),
        "n_spans": len(spans_v),
        "spoken_wps": round(spoken_wps, 2),
        "silent_cnt": silent_cnt,
        "straddle_cnt": straddle_cnt,
        "outlier_cnt": outlier_cnt,
        "uncap_cnt": uncap_cnt,
        "overlap_cnt": overlap_cnt,
        "overflow_cnt": overflow_cnt,
        "mean_onset": round(mean_onset, 3),
        "max_onset": round(max_onset, 3),
        "bad": bad,
        "warn": warn,
        "rows": rows,
    }


def _load_font(size, w=650):
    try:
        if os.path.exists(FONT_MAIN):
            f = ImageFont.truetype(FONT_MAIN, size)
            try:
                f.set_variation_by_axes([w])
            except Exception:
                pass
            return f
    except Exception:
        pass
    return ImageFont.load_default()


def render_sync_timeline(subs_list, vad, audit_res, out_path, lead=LEAD_DEFAULT, title="", method=""):
    """Buat gambar timeline QC visual (check/sync_timeline.png): gelombang/span suara VO sejajar blok caption."""
    dur = max(vad["dur"] + lead + 0.5, max((s["e"] for s in subs_list), default=10.0))
    sec_per_row = 15.0
    n_rows = max(1, int(math.ceil(dur / sec_per_row)))
    W_IMG = 1440
    PAD_L, PAD_R = 68, 28
    TRACK_W = W_IMG - PAD_L - PAD_R
    HEADER_H = 88
    ROW_H = 112
    H_IMG = HEADER_H + n_rows * ROW_H + 34

    im = Image.new("RGB", (W_IMG, H_IMG), (14, 16, 22))
    dr = ImageDraw.Draw(im)
    f_title = _load_font(22, 800)
    f_meta = _load_font(15, 700)
    f_lbl = _load_font(13, 700)
    f_sub = _load_font(12, 700)

    ok_col = (72, 208, 130) if not audit_res["bad"] else (238, 86, 86)
    status = "LOLOS QC SINKRON" if not audit_res["bad"] else "GAGAL QC SINKRON (%d masalah)" % len(audit_res["bad"])
    dr.text((22, 14), f"QC SINKRONISASI AUDIO vs CAPTION — {title or 'Horor Malam'}", fill=(242, 240, 232), font=f_title)
    dr.text(
        (22, 46),
        f"{status} | Skor: {audit_res['score']:.0f}% | Metode: {method or '-'} | "
        f"Sub: {audit_res['n_subs']} | Span VO: {audit_res['n_spans']} | "
        f"Hening: {audit_res['silent_cnt']} | Tanpa Caption: {audit_res['uncap_cnt']} | "
        f"Onset rata2: {audit_res['mean_onset']:.2f}s (maks {audit_res['max_onset']:.2f}s)",
        fill=ok_col,
        font=f_meta,
    )
    # Legenda singkat
    dr.rectangle([W_IMG - 420, 18, W_IMG - 404, 32], fill=(56, 178, 112))
    dr.text((W_IMG - 398, 17), "Suara VO Aktif", fill=(190, 200, 210), font=f_lbl)
    dr.rectangle([W_IMG - 275, 18, W_IMG - 259, 32], fill=(70, 145, 225))
    dr.text((W_IMG - 253, 17), "Caption OK", fill=(190, 200, 210), font=f_lbl)
    dr.rectangle([W_IMG - 155, 18, W_IMG - 139, 32], fill=(220, 68, 68))
    dr.text((W_IMG - 133, 17), "Caption Meleset", fill=(190, 200, 210), font=f_lbl)

    db = vad["db"]
    hop = vad["hop"]
    spans_v = [(a + lead, b + lead) for a, b in vad["spans"]]
    rows_meta = {r["idx"]: r for r in audit_res.get("rows", [])}

    for r_idx in range(n_rows):
        t_start = r_idx * sec_per_row
        t_end = t_start + sec_per_row
        y0 = HEADER_H + r_idx * ROW_H

        # Latar baris
        dr.rectangle([PAD_L, y0 + 18, PAD_L + TRACK_W, y0 + 54], fill=(24, 28, 38), outline=(44, 50, 66))
        dr.rectangle([PAD_L, y0 + 58, PAD_L + TRACK_W, y0 + 96], fill=(20, 24, 34), outline=(44, 50, 66))
        dr.text((10, y0 + 28), "VO", fill=(130, 210, 160), font=f_lbl)
        dr.text((10, y0 + 68), "SUB", fill=(140, 185, 245), font=f_lbl)

        # Garis detik
        for sec in range(int(t_start), int(t_end) + 1):
            x = PAD_L + int((sec - t_start) / sec_per_row * TRACK_W)
            dr.line([(x, y0 + 16), (x, y0 + 96)], fill=(38, 44, 58), width=1)
            if sec % 1 == 0:
                dr.text((x + 2, y0 + 1), f"{sec}s", fill=(125, 134, 152), font=f_lbl)

        # Gambar blok span VO aktif + amplitudo dB
        for sa, sb in spans_v:
            if sb < t_start or sa > t_end:
                continue
            xa = PAD_L + int(max(0.0, sa - t_start) / sec_per_row * TRACK_W)
            xb = PAD_L + int(min(sec_per_row, sb - t_start) / sec_per_row * TRACK_W)
            dr.rectangle([xa, y0 + 20, max(xa + 2, xb), y0 + 52], fill=(42, 132, 86))

        # Sampel energi suara per 2px
        for px in range(0, TRACK_W, 2):
            t_cur = t_start + (px / TRACK_W) * sec_per_row
            fi = int(round((t_cur - lead) / hop))
            if 0 <= fi < len(db):
                lv = max(0.0, min(1.0, (float(db[fi]) + 55.0) / 45.0))
                bh = int(lv * 28)
                if bh > 1:
                    col = (95, 225, 145) if vad["act"][fi] else (75, 86, 105)
                    dr.line([(PAD_L + px, y0 + 52), (PAD_L + px, y0 + 52 - bh)], fill=col, width=1)

        # Gambar blok subtitle
        for idx, s in enumerate(subs_list, 1):
            sa, sb = s["s"], s["e"]
            if sb < t_start or sa > t_end:
                continue
            xa = PAD_L + int(max(0.0, sa - t_start) / sec_per_row * TRACK_W)
            xb = PAD_L + int(min(sec_per_row, sb - t_start) / sec_per_row * TRACK_W)
            flag = rows_meta.get(idx, {}).get("flag")
            if flag == "SILENT":
                fill_c, out_c = (195, 48, 48), (255, 140, 140)
            elif flag in ("STRADDLE", "RATE"):
                fill_c, out_c = (195, 132, 36), (255, 215, 120)
            else:
                fill_c, out_c = (48, 106, 178), (125, 185, 250)
            dr.rectangle([xa, y0 + 60, max(xa + 3, xb), y0 + 94], fill=fill_c, outline=out_c)
            box_w = max(0, xb - xa - 6)
            if box_w >= 26:
                txt = s["text"]
                max_ch = max(3, int(box_w / 7.0))
                if len(txt) > max_ch:
                    txt = txt[:max_ch - 1] + "…"
                dr.text((xa + 4, y0 + 70), txt, fill=(250, 250, 252), font=f_sub)

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    im.save(out_path)
    return out_path


def render_mp4_sync_sheet(mp4_path, srt_path, vad, out_path, lead=LEAD_DEFAULT, pen_start=None, max_samples=16):
    """Ambil potongan area subtitle dari MP4 FINAL pada titik tengah span suara VO -> check/qc_sync.png."""
    subs = parse_srt(srt_path) if os.path.exists(srt_path) else []
    spans_v = [(a + lead, b + lead) for a, b in vad["spans"] if (b - a) >= 0.35]
    if pen_start is not None:
        spans_v = [sp for sp in spans_v if sp[0] < pen_start - 0.15]
    if not spans_v:
        return None

    # Pilih sampel merata sepanjang video
    if len(spans_v) > max_samples:
        idxs = [int(round(i * (len(spans_v) - 1) / (max_samples - 1))) for i in range(max_samples)]
        chosen = [spans_v[i] for i in idxs]
    else:
        chosen = spans_v

    f_hdr = _load_font(18, 800)
    f_txt = _load_font(16, 700)
    f_sm = _load_font(13, 650)
    db = vad["db"]
    hop = vad["hop"]

    lebar = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width", "-of", "csv=p=0", mp4_path], capture_output=True, text=True).stdout.strip().startswith("1920")
    potong = "1080:200:420:820" if lebar else "1080:200:0:1240"
    row_imgs = []
    tmp_dir = os.path.join(os.path.dirname(os.path.abspath(out_path)), "_sync_tmp")
    os.makedirs(tmp_dir, exist_ok=True)
    try:
        for i, (sa, sb) in enumerate(chosen):
            mid = (sa + sb) / 2.0
            jp = os.path.join(tmp_dir, f"s{i:02d}.jpg")
            subprocess.run(
                ["ffmpeg", "-y", "-v", "error", "-ss", f"{mid:.2f}", "-i", mp4_path,
                 "-frames:v", "1", "-vf", "crop=" + potong + ",scale=540:100", jp],
                capture_output=True,
            )
            crop = Image.open(jp).convert("RGB") if os.path.exists(jp) else Image.new("RGB", (540, 100), (20, 20, 25))
            # Cari subtitle SRT pada t=mid
            active = [s["text"] for s in subs if s["s"] <= mid <= s["e"]]
            exp_txt = " | ".join(active) if active else "(TIDAK ADA SUBTITLE!)"
            fi = int(round((mid - lead) / hop))
            lv_db = float(db[fi]) if 0 <= fi < len(db) else -60.0

            row = Image.new("RGB", (1120, 104), (16, 18, 26))
            row.paste(crop, (2, 2))
            dr = ImageDraw.Draw(row)
            dr.rectangle([546, 2, 1118, 102], fill=(22, 25, 35), outline=(48, 54, 72))
            ok = bool(active)
            badge_col = (72, 208, 130) if ok else (238, 86, 86)
            dr.text((560, 12), f"#{i + 1:02d}  t = {mid:6.2f}s   (VO aktif {sa:.2f}–{sb:.2f}s | {lv_db:.1f} dB)", fill=(245, 210, 115), font=f_sm)
            dr.text((560, 40), f"SRT: {exp_txt[:56]}", fill=(240, 240, 245) if ok else (255, 110, 110), font=f_txt)
            dr.text((560, 72), "CEK: Cocokkan teks gambar kiri dengan teks SRT di atas", fill=badge_col, font=f_sm)
            row_imgs.append(row)
    finally:
        for fn in os.listdir(tmp_dir):
            try:
                os.remove(os.path.join(tmp_dir, fn))
            except OSError:
                pass
        try:
            os.rmdir(tmp_dir)
        except OSError:
            pass

    HDR = 56
    sheet = Image.new("RGB", (1120, HDR + len(row_imgs) * 106 + 8), (12, 14, 20))
    dr = ImageDraw.Draw(sheet)
    dr.text((16, 14), f"QC VERIFIKASI CAPTION MP4 FINAL — {os.path.basename(mp4_path)} ({len(row_imgs)} sampel titik suara VO)", fill=(242, 240, 232), font=f_hdr)
    for i, r in enumerate(row_imgs):
        sheet.paste(r, (0, HDR + i * 106))
    sheet.save(out_path, quality=90)
    return out_path
