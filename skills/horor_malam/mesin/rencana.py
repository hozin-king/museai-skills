# rencana.py v2 (gaya HOROR MALAM — Siluet Organik, Lampu Teplok, Parallax 3D, Shot Sinematik & Audio Mixkit)
# rencana.json -> TITLE, NASKAH, KEYS, heads(), stamps(), sfx(), scenes(), setup()
# Claude TIDAK menulis kode animasi. Cukup tulis rencana.json (lihat references/rencana.md).
import os, json, math, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import mpweb as M
from mpweb import W, H, S, cl, lerp, eo, eio, back, sg, win, rgb, alpha, mix, Cv

DIR = os.getcwd()
R = json.load(open(os.path.join(DIR, "rencana.json"), encoding="utf-8"))
HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(HERE)
FONT_DIR = os.path.join(SKILL_DIR, "font")
AUDIO_DIR = os.path.join(SKILL_DIR, "assets", "audio")
FONT_TYPE = os.path.join(FONT_DIR, "SpecialElite-Regular.ttf")
FONT_MAIN = os.path.join(FONT_DIR, "Montserrat-VF.ttf")

TITLE = re.sub(r'[\\/:*?"<>|]', "", R["judul"]).strip()
NASKAH = R["naskah"].strip()
MUSIC = None
HANDLE = R.get("handle", "@namachannelkamu")
SERI = R.get("seri", "")
WARNA_KUNCI_OPT = R.get("warna_kunci", "biru")
NO_HEAD_CHECK = True
RITME = 8.0

# ---------- palet horor ----------
K = dict(
    bg0="#05060A", bg1="#0D0F18",
    wood0="#140D08", wood1="#26170C", wood2="#3B2311",
    amber="#E9A246", amberD="#8A5218", lamp="#FFD996",
    cold="#8BBCE6", coldD="#2B4868", moon="#DCE9F7",
    blood="#D64040", bloodD="#6E1818",
    cream="#F0ECE3", sub="#A7A196",
    sil="#060508", sil2="#110E13",
)
KEY_COLORS = {
    "biru": K["cold"], "es": K["cold"], "merah": K["blood"],
    "darah": K["blood"], "amber": K["amber"], "emas": K["amber"],
}
KEY_COL = KEY_COLORS.get(str(WARNA_KUNCI_OPT).lower(), K["cold"])

# ---------- font cache ----------
_FC = {}
def hfont(size, style="main", w=600):
    k = (int(round(size * S)), style, w)
    if k not in _FC:
        path = FONT_TYPE if (style == "horor" and os.path.exists(FONT_TYPE)) else FONT_MAIN
        f = ImageFont.truetype(path, max(8, k[0]))
        if style != "horor":
            try: f.set_variation_by_axes([w])
            except Exception: pass
        _FC[k] = f
    return _FC[k]

def htw(txt, size, style="main", w=600):
    return hfont(size, style, w).getlength(txt) / S

def draw_txt(c, txt, x, y, size, fill=K["cream"], style="main", w=700, a=1.0,
             stroke="#050507", sw=6, anchor="mm", spacing=0):
    if a <= 0.01 or not txt: return
    f = hfont(size, style, w)
    pad = int((sw + 10) * S)
    wd = int(f.getlength(txt) + 2 * pad + max(0, len(txt) - 1) * spacing * S)
    ht = int(size * S * 1.55 + 2 * pad)
    im = Image.new("RGBA", (max(4, wd), max(4, ht)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    sc_col = alpha(stroke, 0.88) if stroke else None
    if spacing:
        cx = pad
        for ch in txt:
            if sc_col and sw > 0:
                d.text((cx, ht / 2), ch, font=f, fill=rgb(fill), anchor="lm",
                       stroke_width=int(sw * S), stroke_fill=sc_col)
            else:
                d.text((cx, ht / 2), ch, font=f, fill=rgb(fill), anchor="lm")
            cx += f.getlength(ch) + spacing * S
    else:
        if sc_col and sw > 0:
            d.text((wd / 2, ht / 2), txt, font=f, fill=rgb(fill), anchor="mm",
                   stroke_width=int(sw * S), stroke_fill=sc_col)
        else:
            d.text((wd / 2, ht / 2), txt, font=f, fill=rgb(fill), anchor="mm")
    if a < 0.995:
        im = Image.merge("RGBA", im.split()[:3] + (im.getchannel("A").point(lambda v: int(v * a)),))
    px, py = (x + M.OX) * S, y * S
    if anchor == "mm": px -= wd / 2; py -= ht / 2
    elif anchor == "lm": py -= ht / 2
    elif anchor == "rm": px -= wd; py -= ht / 2
    c._clip_paste(im, px, py)

def wrap_txt(txt, size, maxw, style="main", w=700):
    words = txt.split(); lines = []; cur = []
    for wd in words:
        cand = " ".join(cur + [wd])
        if cur and htw(cand, size, style, w) > maxw:
            lines.append(" ".join(cur)); cur = [wd]
        else:
            cur.append(wd)
    if cur: lines.append(" ".join(cur))
    return lines

# ---------- frasa -> KEYS ----------
_ph = []
def _add(p):
    if p and isinstance(p, str) and p not in _ph: _ph.append(p)

pen = R.get("penutup")
for b in R["bab"]:
    _add(b.get("mulai"))
    for it in b.get("isi", []):
        for k in ("saat", "sampai", "hantu_muncul"): _add(it.get(k))
if pen:
    _add(pen.get("saat"))
for s in R.get("sfx", []): _add(s[0])
KEYS = {p: p for p in _ph}
def T(A, p, d=0.0): return A.get(p, d) if p else d

def heads(A, DUR):
    out = []
    for b in R["bab"]:
        t0 = T(A, b.get("mulai"), 0.0) if b.get("mulai") else 0.0
        out.append([t0, b.get("label", SERI), []])
    if pen and pen.get("saat"):
        out.append([T(A, pen["saat"]), "", []])
    return sorted(out, key=lambda x: x[0])

def stamps(A, DUR): return []

# ---------- SFX otomatis (prioritas: file user -> bundel Mixkit -> synth fallback) ----------
def _files():
    fs = []
    for d in (os.path.join(DIR, "sfx"), DIR, AUDIO_DIR):
        if os.path.isdir(d):
            fs += [os.path.join(d, f) for f in sorted(os.listdir(d))
                   if f.lower().endswith((".mp3", ".wav", ".m4a", ".ogg"))]
    return fs

def _pick(pat, fallback_synth=None):
    for f in _files():
        b = os.path.basename(f).lower()
        if re.search(pat, b) and not re.search(r"musik|music|bgm|backsound|^vo|voice|suara|narasi|mix\.wav", b):
            return f
    return f"synth:{fallback_synth}" if fallback_synth else None

def sfx(A, fx, SFX, SFXM):
    swish = _pick(r"swish|sweep|whoosh|wind|angin|transisi", "whoosh")
    impact = _pick(r"impact|boom|terror|hit|hentak|sting", "impact")
    heart = _pick(r"detak|heart|jantung|drum", "detak")
    creak = _pick(r"derit|creak|pintu", "derit")
    shutter = _pick(r"shutter|kamera|klik", "shutter")
    clock = _pick(r"jam|clock|tick", "jam")
    for i, b in enumerate(R["bab"]):
        bt0 = T(A, b["mulai"]) if b.get("mulai") else 0.0
        if i and swish and b.get("mulai"):
            fx(swish, max(0.0, bt0 - 0.25), -20)
        if b.get("latar") == "intip_pintu" and creak:
            fx(creak, bt0 + 0.1, -15)
        if b.get("jam_dinding") and clock:
            fx(clock, bt0 + 0.4, -22, 3.8)
        for it in b.get("isi", []):
            j = it.get("jenis")
            a0 = T(A, it.get("saat"), bt0)
            if j == "hantu" and it.get("saat"):
                fx(impact, a0 - 0.05, -14)
            elif j == "kilat":
                if b.get("kamera_hp") and shutter:
                    fx(shutter, a0, -12)
                else:
                    fx(creak if not it.get("getar") else impact, a0, -14)
                if it.get("getar"): fx(impact, a0, -13)
            elif j == "foto_bingkai" and it.get("hantu_muncul"):
                fx(heart, T(A, it["hantu_muncul"]) - 0.15, -15)
            elif j == "jam" and clock:
                fx(clock, a0, -21, 3.5)
    if pen and pen.get("saat") and impact:
        fx(impact, T(A, pen["saat"]) - 0.1, -16)
    for s in R.get("sfx", []):
        fx(s[1], T(A, s[0]), s[2] if len(s) > 2 else -15)

# ---------- tekstur precomputed (cepat, tajam & sinematik) ----------
_TEX = {}
_IMG = {}

def img_load(name):
    if name not in _IMG:
        p = next((os.path.join(d, name) for d in (DIR, os.path.join(DIR, "gambar"))
                  if os.path.exists(os.path.join(d, name))), None)
        _IMG[name] = Image.open(p).convert("RGBA") if p else None
    return _IMG[name]

def _radial_glow(size, color_rgb, peak_alpha=210, power=2.1):
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    r = np.sqrt(((xx - size / 2) / (size / 2)) ** 2 + ((yy - size / 2) / (size / 2)) ** 2)
    a = np.clip(1.0 - r, 0.0, 1.0) ** power * peak_alpha
    arr = np.zeros((size, size, 4), dtype=np.uint8)
    arr[..., 0] = color_rgb[0]; arr[..., 1] = color_rgb[1]; arr[..., 2] = color_rgb[2]
    arr[..., 3] = a.astype(np.uint8)
    return Image.fromarray(arr, "RGBA")

def _make_wood(w, h):
    rng = np.random.default_rng(42)
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    xx = np.linspace(0, 1, w, dtype=np.float32)[None, :]
    base_r = (38 * (1 - 0.55 * yy) + 13).astype(np.float32)
    base_g = (23 * (1 - 0.60 * yy) + 8).astype(np.float32)
    base_b = (12 * (1 - 0.65 * yy) + 6).astype(np.float32)
    planks = 9
    plank_id = (xx * planks).astype(np.int32)
    plank_shade = (rng.uniform(-0.15, 0.15, planks + 1)[plank_id]).astype(np.float32)
    seam = ((xx * planks) % 1.0)
    seam_mask = np.where((seam < 0.018) | (seam > 0.985), 0.38, 1.0).astype(np.float32)
    fiber = rng.normal(0, 1.0, (h // 4, w // 4)).astype(np.float32)
    fiber_im = Image.fromarray(np.clip(128 + fiber * 20, 0, 255).astype(np.uint8)).resize((w, h), Image.BILINEAR)
    f_arr = (np.asarray(fiber_im, dtype=np.float32) - 128.0) / 128.0 * 0.2
    mod = (1.0 + plank_shade + f_arr) * seam_mask
    arr = np.zeros((h, w, 4), dtype=np.uint8)
    arr[..., 0] = np.clip(base_r * mod, 0, 255).astype(np.uint8)
    arr[..., 1] = np.clip(base_g * mod, 0, 255).astype(np.uint8)
    arr[..., 2] = np.clip(base_b * mod, 0, 255).astype(np.uint8)
    arr[..., 3] = 255
    return Image.fromarray(arr, "RGBA")

def _make_vignette(w, h):
    yy = np.linspace(-1, 1, h, dtype=np.float32)[:, None]
    xx = np.linspace(-1, 1, w, dtype=np.float32)[None, :]
    r = np.sqrt((xx * 1.06) ** 2 + (yy * 0.86) ** 2)
    a = np.clip((r - 0.34) / 0.96, 0.0, 1.0) ** 1.65 * 228
    bot = np.clip((yy - 0.36) / 0.64, 0.0, 1.0) ** 1.3 * 165
    arr = np.zeros((h, w, 4), dtype=np.uint8)
    arr[..., 0] = 4; arr[..., 1] = 4; arr[..., 2] = 7
    arr[..., 3] = np.clip(np.maximum(a, bot), 0, 240).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")

def _make_fog_strip(w, h, tint=(155, 180, 205), seed_val=9):
    """Kabut mulus tanpa garis sambungan (periodik secara horizontal, bebas artefak kotak)."""
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    xx = np.linspace(0, 2 * math.pi, w, endpoint=False, dtype=np.float32)[None, :]
    rng = np.random.default_rng(seed_val)
    wave = np.zeros((h, w), dtype=np.float32)
    for freq_x, freq_y, amp in ((1, 1.2, 0.38), (2, 2.1, 0.28), (3, 3.0, 0.18), (5, 4.2, 0.10)):
        px = rng.uniform(0, 2 * math.pi); py = rng.uniform(0, 2 * math.pi)
        wave += amp * (0.5 + 0.5 * np.sin(freq_x * xx + px + 1.4 * np.sin(freq_y * math.pi * yy + py)))
    env = np.clip(np.sin(np.pi * yy), 0.0, 1.0) ** 1.5
    alpha_arr = np.clip((wave - 0.25) * 1.45, 0.0, 1.0) * env * 112
    arr = np.zeros((h, w, 4), dtype=np.uint8)
    arr[..., 0] = tint[0]; arr[..., 1] = tint[1]; arr[..., 2] = tint[2]
    arr[..., 3] = np.clip(alpha_arr, 0, 255).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")

def _make_cone(w, h, col=(242, 164, 62), peak=82):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(w * 0.47, 0), (w * 0.53, 0), (w * 0.94, h), (w * 0.06, h)], fill=(col[0], col[1], col[2], peak))
    im = im.filter(ImageFilter.GaussianBlur(radius=max(12, int(34 * S))))
    arr = np.asarray(im, dtype=np.float32).copy()
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    arr[..., 3] *= np.clip(1.0 - 0.52 * (yy ** 1.4), 0.15, 1.0)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")

def _make_moonbeam(w, h):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(w * 0.58, h * 0.14), (w * 0.88, h * 0.14), (w * 0.48, h * 0.84), (w * 0.10, h * 0.84)], fill=(138, 188, 238, 44))
    return im.filter(ImageFilter.GaussianBlur(radius=max(12, int(30 * S))))

def _make_fg_blur(w, h, kind):
    """Lapisan foreground buram (depth of field 3D) di pinggir layar."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    col = (5, 4, 7, 235)
    if kind == "pintu":
        # Dark out-of-focus doorframe left & top edge
        k = 0.05 if M.LEBAR else 0.13
        d.rectangle([0, 0, int(w * k), h], fill=col)
        d.rectangle([int(w * (1.01 - k)), 0, w, h], fill=col)
        d.rectangle([0, 0, w, int(h * 0.07)], fill=col)
    elif kind == "tirai":
        # Swaying blurred curtain drapes left & right
        d.polygon([(0, 0), (int(w * 0.17), 0), (int(w * 0.11), int(h * 0.55)), (int(w * 0.15), h), (0, h)], fill=(7, 9, 14, 215))
        d.polygon([(w, 0), (int(w * 0.83), 0), (int(w * 0.89), int(h * 0.55)), (int(w * 0.85), h), (w, h)], fill=(7, 9, 14, 215))
    elif kind == "daun":
        # Tropical leaves silhouette at top-left & bottom-right corners
        d.polygon([(0, 0), (int(w * 0.36), 0), (int(w * 0.22), int(h * 0.14)), (int(w * 0.08), int(h * 0.24)), (0, int(h * 0.28))], fill=col)
        d.polygon([(w, int(h * 0.66)), (w, h), (int(w * 0.68), h), (int(w * 0.78), int(h * 0.82))], fill=col)
    return im.filter(ImageFilter.GaussianBlur(radius=max(8, int(14 * S))))

def _make_grain(w, h, seed_val):
    rng = np.random.default_rng(seed_val)
    gw, gh = w // 2, h // 2
    g = rng.integers(0, 255, (gh, gw), dtype=np.uint8)
    arr = np.zeros((gh, gw, 4), dtype=np.uint8)
    arr[..., 0] = g; arr[..., 1] = g; arr[..., 2] = g; arr[..., 3] = 8
    return Image.fromarray(arr, "RGBA").resize((w, h), Image.BILINEAR)

def setup(D, _DIR):
    sw, sh = M.WL * S, H * S
    _TEX["vig"] = _make_vignette(sw, sh)
    _TEX["wood"] = _make_wood(sw, sh)
    _TEX["glow_amber"] = _radial_glow(int(980 * S), (238, 152, 54), peak_alpha=185, power=1.9)
    _TEX["glow_bulb"] = _radial_glow(int(260 * S), (255, 224, 155), peak_alpha=235, power=2.3)
    _TEX["glow_cold"] = _radial_glow(int(820 * S), (125, 178, 232), peak_alpha=160, power=2.0)
    _TEX["glow_blood"] = _radial_glow(int(720 * S), (210, 48, 48), peak_alpha=145, power=2.1)
    _TEX["fog_cold"] = _make_fog_strip(sw, int(520 * S), (145, 178, 210), 11)
    _TEX["fog_warm"] = _make_fog_strip(sw, int(480 * S), (195, 145, 95), 23)
    _TEX["cone_amber"] = _make_cone(sw, int(1320 * S), (242, 162, 62), 80)
    _TEX["moonbeam"] = _make_moonbeam(sw, sh)
    _TEX["fg_pintu"] = _make_fg_blur(sw, sh, "pintu")
    _TEX["fg_tirai"] = _make_fg_blur(sw, sh, "tirai")
    _TEX["fg_daun"] = _make_fg_blur(sw, sh, "daun")
    _TEX["grain"] = _make_grain(sw, sh, 101)

# ---------- efek atmosfer (flicker, hujan, kabut, debu, lampu teplok, jam dinding, kursi goyang) ----------
def lamp_flicker(t, kuat=1.0):
    f = 0.90 + 0.06 * math.sin(t * 7.3) + 0.04 * math.sin(t * 19.7)
    dip = math.sin(t * 1.9) * math.sin(t * 5.1)
    if dip > 0.85: f *= (1.0 - 0.38 * kuat)
    return cl(f, 0.35, 1.05)

def draw_fog(c, t, y=1060, warna="cold", speed=26.0, op=0.85):
    fg = _TEX.get("fog_warm" if warna == "warm" else "fog_cold")
    if not fg: return
    sw = fg.width
    dx = int((t * speed * S) % sw)
    if op < 0.99:
        fg = Image.merge("RGBA", fg.split()[:3] + (fg.getchannel("A").point(lambda v: int(v * op)),))
    c._clip_paste(fg, -dx, int(y * S))
    c._clip_paste(fg, sw - dx, int(y * S))

def draw_rain(c, t, box=None, count=48, col=(175, 210, 240, 85)):
    """Hujan malam miring (di seluruh layar atau di dalam jendela box=(x,y,w,h))."""
    x0, y0, bw, bh = box or (-M.OX, 0, M.WL, H); count = count if box or not M.LEBAR else count * 3
    R_ = M.seed(63)
    for i in range(count):
        rx = x0 + (R_() * bw - t * (110 + R_() * 60)) % bw
        ry = y0 + (R_() * bh + t * (480 + R_() * 240)) % bh
        L = 22 + R_() * 26
        ex, ey = rx - L * 0.22, ry + L
        if box:
            if ry > y0 + bh - 6 or rx < x0 + 6: continue
        c.ln([(rx, ry), (ex, ey)], col, 2.0, cam=(box is not None))

def draw_dust(c, t, col=(255, 215, 148), n=24):
    R_ = M.seed(37)
    for i in range(n):
        x0 = R_() * M.WL; y0 = R_() * H; sp = 10 + R_() * 22
        x = (x0 + math.sin(t * 0.7 + i) * 32) % M.WL - M.OX
        y = (y0 - t * sp) % H
        rad = 1.6 + R_() * 2.8
        al = int((0.2 + 0.65 * abs(math.sin(t * 1.6 + i * 1.3))) * 135)
        c.circ(x, y, rad, (col[0], col[1], col[2], al), cam=False)

def draw_teplok(c, x, y, t, sc=1.0):
    """Lampu teplok / minyak tradisional dengan api berkedip organik."""
    fl = lamp_flicker(t * 1.3, 0.8)
    sw = math.sin(t * 11.0) * 3.5 * sc
    # Warm glow aura
    c.paste(_TEX["glow_amber"], x, y - 35 * sc, sc=0.65 * sc, a=0.72 * fl)
    c.paste(_TEX["glow_bulb"], x, y - 35 * sc, sc=0.45 * sc, a=0.88 * fl)
    # Metal oil base
    c.poly([(x - 28 * sc, y + 36 * sc), (x + 28 * sc, y + 36 * sc),
            (x + 22 * sc, y), (x - 22 * sc, y)], "#18110C", "#4A321F", 3 * sc)
    # Glass chimney
    c.poly([(x - 16 * sc, y), (x + 16 * sc, y), (x + 22 * sc, y - 34 * sc),
            (x + 14 * sc, y - 78 * sc), (x - 14 * sc, y - 78 * sc), (x - 22 * sc, y - 34 * sc)],
           (255, 212, 140, int(42 * fl)), (240, 195, 125, 110), 2.5 * sc)
    # Flickering flame teardrop
    fh = (26 + 6 * math.sin(t * 17)) * sc
    c.poly([(x, y - 10 * sc - fh), (x + 8 * sc + sw * 0.4, y - 16 * sc),
            (x, y - 6 * sc), (x - 8 * sc + sw * 0.4, y - 16 * sc)], K["amber"])
    c.ell(x + sw * 0.2, y - 16 * sc, 4 * sc, 7 * sc, "#FFF6D6")

def draw_wall_clock(c, x, y, t, sc=1.0):
    """Jam dinding kayu tua dengan bandul berayun pelan."""
    c.rect(x - 42 * sc, y - 52 * sc, 84 * sc, 175 * sc, "#120B07", "#2F1E12", 4 * sc, r=10 * sc)
    # Swinging pendulum
    ang = math.sin(t * 3.14) * 0.24
    px = x + math.sin(ang) * 72 * sc
    py = y + 30 * sc + math.cos(ang) * 72 * sc
    c.ln([(x, y + 30 * sc), (px, py)], "#5E4226", 3 * sc)
    c.circ(px, py, 10 * sc, "#B8843E", "#2B1B0F", 2 * sc)
    # Clock dial
    c.circ(x, y, 30 * sc, "#3A2F23", "#1A120C", 4 * sc)
    c.ln([(x, y), (x + 16 * sc, y - 6 * sc)], "#0D0907", 3.5 * sc)  # hour ~3
    c.ln([(x, y), (x, y - 22 * sc)], "#0D0907", 2.5 * sc)  # minute 12

def draw_rocking_chair(c, x, y, t, sc=1.0):
    """Kursi goyang kayu kosong yang bergerak pelan sendiri."""
    rock = math.sin(t * 1.45) * 8 * sc
    col = "#0C0806"; edge = "#2A1B11"
    # Curved rocker base
    c.arc(x, y + 60 * sc, 95 * sc, math.pi * 0.18, math.pi * 0.82, edge, 7 * sc)
    # Seat & tall slatted backrest
    c.poly([(x - 56 * sc + rock * 0.4, y + 35 * sc), (x + 56 * sc + rock * 0.4, y + 35 * sc),
            (x + 48 * sc + rock, y - 95 * sc), (x - 48 * sc + rock, y - 95 * sc)], col, edge, 4 * sc)
    c.ln([(x - 58 * sc + rock * 0.4, y + 38 * sc), (x + 68 * sc + rock * 0.4, y + 38 * sc)], edge, 8 * sc)
    c.ln([(x - 44 * sc + rock * 0.3, y + 38 * sc), (x - 52 * sc, y + 115 * sc)], col, 8 * sc)
    c.ln([(x + 44 * sc + rock * 0.3, y + 38 * sc), (x + 52 * sc, y + 115 * sc)], col, 8 * sc)

def _window_night(c, x, y, w, h, t, moon=True, rain=True, lightning_shadow=False):
    c.rect(x, y, w, h, "#0B1628", "#070506", 8)
    # Periodic brief lightning flash outside window revealing a tall shadow!
    flash = 0.0
    if lightning_shadow:
        cyc = t % 7.5
        if 4.2 < cyc < 4.46:
            flash = math.sin((cyc - 4.2) / 0.26 * math.pi)
    for yy in range(0, h, 16):
        base = mix("#0C1A33", "#1A3254", yy / max(1, h))
        if flash > 0.05: base = mix(base, "#B8D8F8", flash * 0.75)
        c.rect(x, y + yy, w, 17, base)
    if moon:
        mx, my = x + w * 0.68, y + h * 0.28
        c.paste(_TEX["glow_cold"], mx, my, sc=0.35, a=0.55)
        c.circ(mx, my, min(w, h) * 0.17, K["moon"])
        cx = x + ((t * 11) % (w + 120)) - 60
        c.ell(cx, my + 12, w * 0.38, 16, (12, 22, 40, 155))
    # Tall eerie shadow visible ONLY during lightning flash behind glass!
    if flash > 0.15:
        sx, sy = x + w * 0.44, y + h * 0.85
        sc_ = w / 340.0
        c.ell(sx, sy - 195 * sc_, 44 * sc_, 54 * sc_, alpha("#04060A", flash * 0.95))
        c.poly([(sx - 75 * sc_, sy + 40 * sc_), (sx + 75 * sc_, sy + 40 * sc_),
                (sx + 68 * sc_, sy - 135 * sc_), (sx - 68 * sc_, sy - 135 * sc_)], alpha("#04060A", flash * 0.95))
    if rain:
        draw_rain(c, t, (x + 8, y + 8, w - 16, h - 16), 22, (195, 222, 248, 85))
    c.rect(x, y, w, h, None, "#0E0907", 14)
    c.ln([(x + w / 2, y), (x + w / 2, y + h)], "#0E0907", 10)
    c.ln([(x, y + h * 0.45), (x + w, y + h * 0.45)], "#0E0907", 10)
    c.ln([(x, y + h * 0.75), (x + w, y + h * 0.75)], "#0E0907", 8)

def _wall_frame(c, x, y, w, h, figs=3):
    c.rect(x - 6, y - 6, w + 12, h + 12, "#0B0705", "#2B1B10", 3)
    c.rect(x, y, w, h, "#3B2D1E")
    step = w / (figs + 1)
    for i in range(figs):
        fx = x + step * (i + 1)
        fh = h * (0.58 if i == figs // 2 else 0.48)
        c.circ(fx, y + h - fh, w * 0.085, "#150F0B")
        c.ell(fx, y + h - fh * 0.45, w * 0.14, fh * 0.55, "#150F0B")
    c.rect(x, y, w, h, (18, 12, 8, 95))

# ---------- 9 latar & shot sinematik malam Nusantara ----------
def bg_rumah_kayu(c, t, flicker_on=True, hujan=True, kilat_jendela=True, jam_dinding=True, kursi=False):
    c.im.alpha_composite(_TEX["wood"])
    fl = lamp_flicker(t, 1.0 if flicker_on else 0.15)
    c.rect(0, 1460, W, 500, "#0A0706")
    c.ln([(0, 1460), (W, 1460)], "#1E130B", 8)
    _window_night(c, 770, 320, 230, 420, t, moon=True, rain=hujan, lightning_shadow=kilat_jendela)
    c.paste(_TEX["glow_cold"], 885, 530, sc=0.62, a=0.22)
    # Shadowy wardrobe left + small oil lamp (teplok) on top!
    c.rect(-20, 520, 200, 940, "#0D0806", "#1C120B", 4)
    c.ln([(85, 530), (85, 1450)], "#050303", 5)
    draw_teplok(c, 115, 488, t, 0.85)
    if jam_dinding:
        draw_wall_clock(c, 265, 470, t, 0.88)
    else:
        _wall_frame(c, 260, 420, 150, 195, 3)
    _wall_frame(c, 455, 465, 130, 165, 2)
    if kursi:
        draw_rocking_chair(c, 830, 1330, t, 1.05)
    # Swinging overhead bulb + soft volumetric light cone
    sway = math.sin(t * 1.15) * 18
    lx, ly = 540 + sway, 315
    c.ln([(540, 0), (lx, ly)], "#16110D", 4)
    c.paste(_TEX["cone_amber"], lx, ly + 640, sc=1.0, a=0.90 * fl)
    c.paste(_TEX["glow_amber"], lx, ly + 220, sc=1.22, a=0.66 * fl)
    c.paste(_TEX["glow_bulb"], lx, ly, sc=0.85, a=0.92 * fl)
    c.circ(lx, ly, 14, K["lamp"])
    draw_dust(c, t, (255, 212, 138), 22)
    draw_fog(c, t, 1180, "warm", 16, 0.36)

def bg_kamar_gelap(c, t, hujan=True, kilat_jendela=True):
    c.rect(0, 0, W, H, "#050810", cam=False)
    for yy in range(0, H, 24):
        c.rect(0, yy, W, 25, mix("#070C17", "#101B2E", yy / H), cam=False)
    c.rect(0, 1440, W, 500, "#06080E")
    _window_night(c, 650, 270, 310, 560, t, moon=True, rain=hujan, lightning_shadow=kilat_jendela)
    c.paste(_TEX["moonbeam"], W / 2, H / 2, sc=1.0, a=0.95)
    c.paste(_TEX["glow_cold"], 760, 540, sc=1.05, a=0.38)
    sw = math.sin(t * 1.3) * 24
    c.poly([(630, 250), (705, 250), (695 + sw, 860), (620 + sw * 0.5, 860)], (8, 12, 20, 210))
    c.poly([(910, 250), (985, 250), (995 - sw * 0.4, 860), (900 - sw, 860)], (8, 12, 20, 210))
    c.rect(40, 420, 290, 1020, "#0A0C12", "#1B2436", 3)
    c.poly([(245, 430), (328, 445), (328, 1425), (245, 1440)], "#030406")
    draw_dust(c, t, (165, 205, 240), 18)
    draw_fog(c, t, 1160, "cold", 20, 0.58)

def bg_lorong(c, t):
    fl = lamp_flicker(t, 1.0)
    c.rect(0, 0, W, H, "#06070B", cam=False)
    vx = 540
    c.poly([(0, 0), (390, 560), (390, 1240), (0, 1920)], "#110F14", "#1D1820", 3)
    c.poly([(W, 0), (690, 560), (690, 1240), (W, 1920)], "#100E13", "#1D1820", 3)
    c.poly([(0, 0), (W, 0), (690, 560), (390, 560)], "#09080C")
    c.poly([(0, 1920), (W, 1920), (690, 1240), (390, 1240)], "#0C0A0E")
    for k in (-3, -2, -1, 0, 1, 2, 3):
        c.ln([(vx + k * 45, 1240), (vx + k * 230, 1920)], "#18141B", 3)
    c.rect(410, 585, 260, 655, "#050507", "#241D22", 6)
    c.poly([(575, 592), (664, 592), (664, 1236), (575, 1236)], (175, 145, 98, int(125 * fl)))
    c.paste(_TEX["glow_amber"], 580, 910, sc=0.88, a=0.55 * fl)
    c.poly([(575, 1236), (664, 1236), (880, 1780), (420, 1780)], (220, 165, 88, int(38 * fl)))
    draw_fog(c, t, 1080, "cold", 28, 0.74)
    draw_dust(c, t, (215, 185, 130), 20)

def bg_intip_pintu(c, t, u):
    """SHOT SINEMATIK: mengintip dari balik celah pintu kayu tua bertekstur ke ruangan hangat berkabut."""
    fl = lamp_flicker(t, 1.0)
    # Warm haunted room interior behind the door
    c.im.alpha_composite(_TEX["wood"])
    c.rect(0, 1410, W, 520, "#0A0706")
    c.ln([(0, 1410), (W, 1410)], "#281A10", 6)
    # Swinging faint overhead bulb visible through door crack
    sw = math.sin(t * 1.2) * 12
    c.ln([(540, 0), (540 + sw, 360)], "#16110D", 4)
    c.paste(_TEX["cone_amber"], 540 + sw, 980, sc=0.95, a=0.82 * fl)
    c.paste(_TEX["glow_amber"], 540 + sw, 640, sc=1.05, a=0.68 * fl)
    c.paste(_TEX["glow_bulb"], 540 + sw, 360, sc=0.72, a=0.88 * fl)
    c.circ(540 + sw, 360, 12, K["lamp"])
    draw_fog(c, t, 1020, "cold", 24, 0.72)
    # Heavy foreground wooden door panels slowly parting wider (gap 220px -> 470px)
    gap = lerp(220, 470, eio(u))
    lx = int(540 - gap / 2); rx = int(540 + gap / 2)
    c.rect(0, 0, lx, H, "#0C0806", "#2A1B11", 8, cam=False)
    c.rect(rx, 0, W - rx, H, "#0C0806", "#2A1B11", 8, cam=False)
    # Recessed wooden door panel trim & planks
    for px in range(70, max(71, lx - 30), 85):
        c.ln([(px, 0), (px, H)], "#18100A", 4, cam=False)
    for px in range(rx + 60, W - 20, 85):
        c.ln([(px, 0), (px, H)], "#18100A", 4, cam=False)
    c.rect(rx + 36, 260, max(20, W - rx - 72), 600, None, "#22160E", 5, cam=False)
    c.rect(rx + 36, 980, max(20, W - rx - 72), 680, None, "#22160E", 5, cam=False)
    # Door edge wood trim catching warm light from inside
    c.ln([(lx, 0), (lx, H)], alpha(K["amber"], 0.48 * fl), 6, cam=False)
    c.ln([(rx, 0), (rx, H)], alpha(K["amber"], 0.44 * fl), 6, cam=False)
    c.circ(rx + 64, 960, 22, "#24180F", "#523822", 4, cam=False)
    draw_dust(c, t, (235, 200, 148), 20)

def bg_close_up(c, t, u, cahaya="cold", mata_buka=True):
    """SHOT SINEMATIK BARU: close-up wajah siluet dalam bayangan, mata perlahan terbuka kaget."""
    c.rect(0, 0, W, H, "#05070C", cam=False)
    fl = 0.92 + 0.08 * math.sin(t * 8.5)
    gc = "glow_amber" if cahaya == "amber" else "glow_cold"
    rim_col = K["amber"] if cahaya == "amber" else K["cold"]
    # Dramatic under-lighting (phone or oil lamp glow from below)
    c.paste(_TEX[gc], 540, 1180, sc=1.45, a=0.88 * fl)
    # Large head & shoulders silhouette filling frame
    br = math.sin(t * 2.1) * 5.0
    # Stronger cold/amber under-rim light pass + core pitch shadow pass
    for ox, oy, col in ((0, 18, alpha(rim_col, 0.78 * fl)), (0, 0, "#07080D")):
        # Shoulders
        c.poly([(-40, 1920), (1120, 1920), (960, 1180 + br + oy), (700, 1080 + br + oy),
                (380, 1080 + br + oy), (120, 1180 + br + oy)], col)
        # Neck & Head
        c.rect(455 + ox, 940 + br + oy, 170, 200, col)
        c.ell(540 + ox, 760 + br + oy, 205, 255, col)
        # Hair / hijab frame silhouette
        c.poly([(325 + ox, 760 + br + oy), (755 + ox, 760 + br + oy),
                (820 + ox, 1220 + br + oy), (260 + ox, 1220 + br + oy)], col)
    # Faint illuminated smartphone glow spilling up from bottom center
    if cahaya != "amber":
        c.paste(_TEX["glow_cold"], 540, 1520, sc=0.95, a=0.72 * fl)
        c.rect(430, 1500, 220, 24, alpha("#CBE6FF", 0.75 * fl), r=10, cam=False)
    # Chilling eyes slowly opening wide in shadow + tiny light reflection in pupils!
    open_k = eo(cl(u * 1.45)) if mata_buka else 0.85
    ey = 735 + br
    for ex in (455, 625):
        eh = max(2.5, 19 * open_k)
        c.ell(ex, ey, 34, eh, alpha("#DAE8F6", 0.92))
        if open_k > 0.25:
            # Dark iris & tiny trembling pupil
            tr = math.sin(t * 14) * 1.6
            c.circ(ex + tr, ey, 11 * cl(open_k), "#0B0E14")
            c.circ(ex + tr - 3, ey - 3, 3.2, "#FFFFFF")
    draw_dust(c, t, (175, 210, 245) if cahaya != "amber" else (255, 215, 145), 18)

def bg_teras_kabut(c, t, hujan=False):
    c.rect(0, 0, W, H, "#05070C", cam=False)
    for yy in range(0, 1520, 24):
        c.rect(0, yy, W, 25, mix("#060B16", "#13233A", yy / 1520), cam=False)
    c.paste(_TEX["glow_cold"], 540, 420, sc=0.95, a=0.55)
    c.circ(540, 420, 92, K["moon"])
    R_ = M.seed(51)
    for i in range(12 + (2 * M.OX) // 105):
        tx = i * 105 - 30 - M.OX; th = 360 + R_() * 240
        c.circ(tx, 1140 - th * 0.45, 95 + R_() * 60, "#080E18")
        c.rect(tx - 16, 1140 - th * 0.45, 32, th * 0.6, "#080E18")
    sw = math.sin(t * 1.4) * 16
    c.poly([(0, 480), (260 + sw, 560), (220 + sw, 640), (0, 620)], "#05070B")
    c.poly([(W, 420), (800 - sw, 520), (835 - sw, 600), (W, 560)], "#05070B")
    c.rect(-M.OX - (0 if not M.LEBAR else 40), 0, 92 if not M.LEBAR else 240, 1600, "#0A0706", "#1F1610", 3)
    c.rect(W + M.OX - (92 if not M.LEBAR else 200), 0, 92 if not M.LEBAR else 240, 1600, "#0A0706", "#1F1610", 3)
    c.rect(0, 1430, W, 500, "#080709")
    c.ln([(0, 1430), (W, 1430)], "#1E191B", 6)
    if hujan: draw_rain(c, t, None, 50)
    draw_fog(c, t, 1020, "cold", 30, 0.92)
    draw_dust(c, t, (175, 215, 245), 26)

def bg_jalan_desa(c, t, hujan=True):
    c.rect(0, 0, W, H, "#05070C", cam=False)
    for yy in range(0, 1320, 24):
        c.rect(0, yy, W, 25, mix("#050912", "#14243B", yy / 1320), cam=False)
    c.paste(_TEX["glow_cold"], 660, 380, sc=0.9, a=0.52)
    c.circ(660, 380, 82, K["moon"])
    c.rect(0, 1200, W, 740, "#07090F")
    c.poly([(460, 1200), (620, 1200), (960, 1920), (120, 1920)], "#12151E")
    for side in (-1, 1):
        bx = 120 if side < 0 else 960
        c.poly([(bx - 40, 1480), (bx + 40, 1480), (bx + side * 12, 320), (bx - side * 24, 320)], "#050609")
        c.circ(bx + side * 60, 420, 210, "#06080D")
        c.circ(bx - side * 20, 560, 160, "#06080D")
    fl = lamp_flicker(t, 1.2)
    c.ln([(345, 760), (345, 1340)], "#0D0E12", 10)
    c.ln([(345, 760), (425, 785)], "#0D0E12", 8)
    c.paste(_TEX["glow_amber"], 425, 810, sc=0.72, a=0.65 * fl)
    c.circ(425, 795, 11, K["lamp"])
    if hujan: draw_rain(c, t, None, 48)
    draw_fog(c, t, 1040, "cold", 34, 0.90)
    draw_dust(c, t, (195, 215, 235), 22)

def bg_hutan_malam(c, t, hujan=False):
    c.rect(0, 0, W, H, "#04080C", cam=False)
    for yy in range(0, H, 24):
        c.rect(0, yy, W, 25, mix("#040A0E", "#10232B", yy / H), cam=False)
    c.paste(_TEX["glow_cold"], 540, 340, sc=1.1, a=0.45)
    c.circ(540, 340, 78, K["moon"])
    for x0 in (240, 460, 680):
        c.poly([(x0, 260), (x0 + 90, 260), (x0 - 90, 1650), (x0 - 210, 1650)], (140, 200, 215, 22))
    for layer, col, cnt in ((0, "#0A141A", 9), (1, "#060C10", 6), (2, "#030507", 4)):
        R_ = M.seed(80 + layer * 17)
        sw = math.sin(t * 0.7 + layer) * (4 + layer * 4)
        for i in range(cnt * (3 if M.LEBAR else 1)):
            tx = R_() * (M.WL + 160) - 80 - M.OX + sw
            tw_ = 16 + layer * 22 + R_() * 18
            c.rect(tx - tw_ / 2, 0, tw_, H, col)
    c.rect(0, 1480, W, 460, "#040608")
    if hujan: draw_rain(c, t, None, 45)
    draw_fog(c, t, 1080, "cold", 26, 0.95)
    draw_dust(c, t, (165, 220, 215), 28)

def bg_layar_hp(c, t, kamera_hp=False, hitung=None):
    c.rect(0, 0, W, H, "#04060B", cam=False)
    fl = 0.92 + 0.08 * math.sin(t * 9.0)
    c.paste(_TEX["glow_cold"], 540, 1340, sc=1.35, a=0.72 * fl)
    if not kamera_hp:
        c.rect(410, 1340, 260, 360, "#0C121D", "#3A5472", 5, r=28)
        c.rect(426, 1365, 228, 310, (155, 202, 240, int(195 * fl)), r=16)
    else:
        c.rect(72, 160, 936, 1520, None, (220, 235, 250, 75), 3, r=42, cam=False)
        for bx, by, sx, sy in ((130, 240, 1, 1), (950, 240, -1, 1), (130, 1580, 1, -1), (950, 1580, -1, -1)):
            c.ln([(bx, by), (bx + sx * 55, by)], (230, 240, 250, 150), 5, cam=False)
            c.ln([(bx, by), (bx, by + sy * 55)], (230, 240, 250, 150), 5, cam=False)
        if math.sin(t * 5) > -0.2:
            c.circ(170, 285, 11, K["blood"], cam=False)
        draw_txt(c, "REC", 225, 285, 26, K["cream"], "main", 800, 0.85, None, 0)
        c.circ(540, 1590, 44, None, (235, 240, 248, 170), 5, cam=False)
        c.circ(540, 1590, 34, (235, 240, 248, 195), cam=False)
        if hitung:
            draw_txt(c, str(hitung), 540, 620, 145, K["cream"], "horor", 700, 0.88, "#05060A", 8)
    draw_dust(c, t, (165, 205, 245), 18)

# ---------- siluet organik v2 dengan kurva alami & pose cerita ----------
def draw_silhouette(c, x, y, sc, tipe, t, a=1.0, rim="amber", mata="none", rim_side=1, pose="berdiri"):
    """Siluet manusia organik (kurva bahu & lengan alami, rambut berhelai, pose cerita)."""
    if a <= 0.01: return
    br = math.sin(t * 1.85 + x * 0.01) * 4.5 * sc
    sway = math.sin(t * 0.85 + x * 0.02) * 3.5 * sc
    rim_col = K["cold"] if rim == "cold" else (K["blood"] if rim == "blood" else K["amber"])
    body_col = alpha(K["sil"], a)
    rim_rgba = alpha(rim_col, a * 0.62)

    head_dx = (10 * sc if pose == "menoleh" else 0)
    head_dy = (14 * sc if pose == "menunduk" else 0)
    f = lambda dx, dy: (x + dx * sc + sway * (1 - cl((dy + 220) / 560)), y + dy * sc + br * (0.45 if dy < 0 else 0))

    for pass_i in (0, 1):
        ox = (rim_side * 5.0 * sc) if pass_i == 0 else 0
        oy = (-2.8 * sc) if pass_i == 0 else 0
        col = rim_rgba if pass_i == 0 else body_col
        P = lambda dx, dy: (f(dx, dy)[0] + ox, f(dx, dy)[1] + oy)

        sh = 104 if tipe in ("pria", "peci") else (72 if tipe == "anak" else 88)
        waist = sh * (0.88 if tipe in ("wanita", "rambut_panjang") else 0.96)
        hip = sh * (1.28 if tipe in ("hijab", "wanita", "nenek") else 1.04)

        # Natural curved upper torso + waist + skirt/sarong silhouette
        torso = [
            P(-22, -158), P(22, -158),
            P(sh * 0.55, -142), P(sh * 0.92, -118), P(sh, -76),
            P(sh * 0.96, 25), P(waist, 95), P(hip, 295),
            P(-hip, 295), P(-waist, 95), P(-sh * 0.96, 25),
            P(-sh, -76), P(-sh * 0.92, -118), P(-sh * 0.55, -142),
        ]
        c.poly(torso, col)

        # Arms matching story pose
        if pose == "pegang_hp":
            for sd in (-1, 1):
                c.ln([P(sd * sh * 0.88, -100), P(sd * sh * 0.98, -10), P(sd * 32, -35)], col, 28 * sc)
        else:
            # Relaxed natural hanging arms slightly separated from body
            for sd in (-1, 1):
                c.ln([P(sd * sh * 0.9, -98), P(sd * (sh + 10), 15), P(sd * (sh + 4), 125)], col, 26 * sc)

        # Neck
        c.rect(P(-17, -196)[0], P(-17, -196)[1], 34 * sc, 48 * sc, col)

        # Head + organic hair / hijab / peci / sanggul
        hx, hy = P(0, -246)
        hx += head_dx; hy += head_dy
        if tipe == "hijab":
            c.ell(hx, hy + 10 * sc, 62 * sc, 74 * sc, col)
            c.poly([
                (hx - 60 * sc, hy - 12 * sc), (hx + 60 * sc, hy - 12 * sc),
                (hx + 88 * sc, hy + 115 * sc), (hx + 52 * sc, hy + 165 * sc),
                (hx - 52 * sc, hy + 165 * sc), (hx - 88 * sc, hy + 115 * sc),
            ], col)
        elif tipe == "nenek":
            c.ell(hx, hy, 48 * sc, 58 * sc, col)
            c.circ(hx - 6 * sc, hy - 62 * sc, 27 * sc, col)
        elif tipe in ("rambut_panjang", "wanita"):
            ws = math.sin(t * 2.1 + x) * 7 * sc
            c.ell(hx, hy, 50 * sc, 60 * sc, col)
            c.poly([
                (hx - 54 * sc, hy - 15 * sc), (hx + 54 * sc, hy - 15 * sc),
                (hx + 74 * sc + ws, hy + 160 * sc), (hx + 44 * sc + ws * 0.7, hy + 175 * sc),
                (hx + 34 * sc, hy + 40 * sc), (hx - 34 * sc, hy + 40 * sc),
                (hx - 44 * sc + ws * 0.7, hy + 175 * sc), (hx - 74 * sc + ws, hy + 160 * sc),
            ], col)
        elif tipe == "peci":
            c.ell(hx, hy, 48 * sc, 56 * sc, col)
            # Natural tapered peci cap (slightly narrower top, curved crown)
            c.poly([
                (hx - 47 * sc, hy - 34 * sc), (hx + 47 * sc, hy - 34 * sc),
                (hx + 41 * sc, hy - 74 * sc), (hx + 22 * sc, hy - 80 * sc),
                (hx - 22 * sc, hy - 80 * sc), (hx - 41 * sc, hy - 74 * sc),
            ], col)
        else:
            c.ell(hx, hy, 48 * sc, 58 * sc, col)

    # Glowing phone held in hand if pose == "pegang_hp"
    if pose == "pegang_hp":
        px, py = f(0, -45)
        c.paste(_TEX["glow_cold"], px, py - 40 * sc, sc=0.55 * sc, a=0.62 * a)
        c.rect(px - 20 * sc, py - 32 * sc, 40 * sc, 64 * sc, alpha("#B8DCF8", a * 0.92), alpha("#1A2D42", a), 3 * sc, r=6 * sc)

    if mata in ("pucat", "merah"):
        ec = alpha(K["blood"] if mata == "merah" else "#E6F2FF", a * 0.92)
        hx, hy = f(0, -246); hx += head_dx; hy += head_dy
        for ex in (-16 * sc, 16 * sc):
            c.ell(hx + ex, hy - 4 * sc, 5.2 * sc, 2.6 * sc, ec)

# ---------- entitas horor v2 (kabut asap berlapis + creepy head tilt!) ----------
def draw_entity(c, x, y, sc, jenis, t, a=1.0, efek="merayap"):
    if a <= 0.01: return
    if efek == "kedip":
        a *= (1.0 if math.sin(t * 23) > -0.3 else 0.14)
    drift = math.sin(t * 1.35) * 10 * sc

    if jenis == "tangan":
        # Unmistakable pale-lit ghostly hands resting & gripping firmly over both shoulders from behind
        c.paste(_TEX["glow_cold"], x, y - 4 * sc, sc=0.72 * sc, a=0.45 * a)
        for side in (-1, 1):
            # Pale ghostly palm resting clearly on top-front of shoulder
            px = x + side * 78 * sc
            py = y - 8 * sc
            # Curved sleeve/forearm coming from behind upper shoulder
            arm_pts = [
                (px + side * 52 * sc, py - 58 * sc),
                (px + side * 34 * sc, py - 24 * sc),
                (px + side * 14 * sc, py - 6 * sc),
                (px - side * 10 * sc, py + 10 * sc),
                (px - side * 2 * sc, py + 28 * sc),
                (px + side * 32 * sc, py + 12 * sc),
                (px + side * 66 * sc, py - 32 * sc),
            ]
            c.poly(arm_pts, alpha("#1C2A3B", a * 0.92), alpha("#A9D2F2", a * 0.72), 3 * sc)
            # Distinct ghostly pale-blue hand palm resting on chest/shoulder
            c.ell(px - side * 8 * sc, py + 16 * sc, 20 * sc, 15 * sc, alpha("#7FA8CE", a * 0.85), alpha("#D4ECFF", a * 0.8), 2 * sc)
            # 4 clear slender gripping fingers curving downward over chest
            for fi in range(4):
                fx0 = px - side * (18 - fi * 8.5) * sc
                fy0 = py + (22 + fi * 2.0) * sc
                fx1 = fx0 - side * (5 + (1 - fi * 0.25) * 4) * sc
                fy1 = fy0 + (26 + (1 - abs(fi - 1.5) * 0.5) * 10) * sc
                c.ln([(fx0, fy0), (fx1, fy1)], alpha("#8FB8DE", a * 0.92), 6.5 * sc)
                c.circ(fx1, fy1, 3.2 * sc, alpha("#D8EEFF", a * 0.9))
        return

    c.paste(_TEX["glow_cold"], x, y - 90 * sc, sc=0.82 * sc, a=0.40 * a)

    if jenis == "pocong":
        lean = math.sin(t * 1.05) * 16 * sc
        shroud = alpha("#C8D4DE", a * 0.78)
        dark = alpha("#090B10", a * 0.94)
        pts = [(x - 22 * sc + lean, y - 340 * sc), (x + 22 * sc + lean, y - 340 * sc),
               (x + 56 * sc + lean * 0.7, y - 240 * sc), (x + 68 * sc + lean * 0.4, y - 70 * sc),
               (x + 48 * sc, y + 250 * sc), (x - 48 * sc, y + 250 * sc),
               (x - 68 * sc + lean * 0.4, y - 70 * sc), (x - 56 * sc + lean * 0.7, y - 240 * sc)]
        c.poly(pts, shroud, alpha("#6D8296", a * 0.5), 4 * sc)
        c.ln([(x - 28 * sc + lean * 0.9, y - 305 * sc), (x + 28 * sc + lean * 0.9, y - 305 * sc)], dark, 8 * sc)
        c.ln([(x - 42 * sc + lean * 0.7, y - 190 * sc), (x + 42 * sc + lean * 0.7, y - 190 * sc)], dark, 7 * sc)
        c.ln([(x - 56 * sc + lean * 0.3, y + 30 * sc), (x + 56 * sc + lean * 0.3, y + 30 * sc)], dark, 6 * sc)
        c.ell(x + lean * 0.8, y - 242 * sc, 30 * sc, 36 * sc, dark)
        for ex in (-11 * sc, 11 * sc):
            c.circ(x + lean * 0.8 + ex, y - 248 * sc, 3.2 * sc, alpha("#EAF5FF", a * 0.95))

    elif jenis == "kuntilanak":
        hv = math.sin(t * 1.55) * 20 * sc
        tilt = 14 * sc * math.sin(t * 0.9 + 0.5)
        gown = alpha("#BCCBD8", a * 0.68)
        hair = alpha("#050508", a * 0.96)
        c.poly([(x - 54 * sc, y - 150 * sc + hv), (x + 54 * sc, y - 150 * sc + hv),
                (x + 96 * sc + drift, y + 250 * sc + hv), (x - 96 * sc + drift, y + 250 * sc + hv)], gown)
        c.ell(x + tilt, y - 235 * sc + hv, 58 * sc, 66 * sc, hair)
        c.poly([(x - 58 * sc + tilt, y - 230 * sc + hv), (x + 58 * sc + tilt, y - 230 * sc + hv),
                (x + 82 * sc + drift * 0.7, y + 25 * sc + hv), (x + 26 * sc, y - 25 * sc + hv),
                (x - 26 * sc, y - 25 * sc + hv), (x - 82 * sc + drift * 0.7, y + 25 * sc + hv)], hair)
        for ex in (-15 * sc, 15 * sc):
            c.ell(x + tilt + ex, y - 236 * sc + hv, 5.5 * sc, 2.5 * sc, alpha("#F0F8FF", a * 0.95))

    else:
        # bayangan / sosok_tinggi: multi-layer smoky aura + unnatural head tilt!
        tall = 1.38 if jenis == "sosok_tinggi" else 1.06
        tilt_x = (14 + 6 * math.sin(t * 0.85)) * sc  # eerie unnatural head tilt!
        # Soft smoky halo layer behind entity
        c.ell(x + tilt_x, y - 260 * sc * tall, 76 * sc, 88 * sc, alpha("#040509", a * 0.42))
        c.poly([
            (x - 135 * sc, y - 135 * sc * tall), (x + 135 * sc, y - 135 * sc * tall),
            (x + 165 * sc + drift * 0.5, y + 275 * sc), (x - 165 * sc + drift * 0.5, y + 275 * sc),
        ], alpha("#040509", a * 0.36))
        # Rim + core silhouette
        col = alpha("#040407", a * 0.96)
        rim = alpha(K["cold"], a * 0.45)
        for ox, cc in ((4.5 * sc, rim), (0, col)):
            c.poly([
                (x - 28 * sc + ox, y - 210 * sc * tall), (x + 28 * sc + ox, y - 210 * sc * tall),
                (x + 112 * sc + ox, y - 135 * sc * tall), (x + 132 * sc + ox + drift * 0.4, y + 270 * sc),
                (x - 132 * sc + ox + drift * 0.4, y + 270 * sc), (x - 112 * sc + ox, y - 135 * sc * tall),
            ], cc)
            c.ell(x + tilt_x + ox, y - 260 * sc * tall, 54 * sc, 66 * sc, cc)
        # Eyes angled slightly with head tilt
        for i_e, ex in enumerate((-17 * sc, 17 * sc)):
            ey_off = (-3.5 if i_e == 0 else 3.5) * sc
            c.ell(x + tilt_x + ex, y - 264 * sc * tall + ey_off, 6.5 * sc, 2.8 * sc, alpha("#EBF5FF", a * 0.96))

# ---------- item cerita ----------
def draw_item(c, t, it, A, t0, t_end, rim_mode):
    j = it.get("jenis")
    a0 = T(A, it.get("saat"), t0)
    if t < a0 - 0.05: return
    dur_in = it.get("durasi_masuk", 0.9)
    a = cl((t - a0) / max(0.15, dur_in))
    if it.get("sampai"):
        t1 = T(A, it["sampai"], t_end)
        if t > t1 + 0.4: return
        a *= (1 - cl((t - t1) / 0.4))

    if j == "sosok":
        x = it.get("x", 540); y = it.get("y", 1180); sc = it.get("skala", 1.15)
        if it.get("muncul") == "geser":
            x += (1 - eo(a)) * (120 if x >= 540 else -120)
        draw_silhouette(c, x, y, sc, it.get("tipe", "wanita"), t, a,
                        it.get("rim", rim_mode), it.get("mata", "none"),
                        it.get("sisi_cahaya", 1), it.get("pose", "berdiri"))

    elif j == "hantu":
        x = it.get("x", 540); y = it.get("y", 1040); sc = it.get("skala", 1.1)
        ef = it.get("efek", "merayap")
        if ef == "merayap":
            y += (1 - eo(a)) * 90
            sc *= lerp(0.86, 1.0, eo(a))
        draw_entity(c, x, y, sc, it.get("bentuk", "bayangan"), t, a * it.get("opasitas", 0.92), ef)

    elif j == "foto_bingkai":
        x = it.get("x", 540); y = it.get("y", 720)
        w = it.get("lebar", 460); h = it.get("tinggi", 540)
        c.rect(x - w / 2 - 14, y - h / 2 - 14, w + 28, h + 28, alpha("#120D0A", a), alpha("#3A2A1D", a), 5)
        c.rect(x - w / 2, y - h / 2, w, h, alpha("#2B231B", a))
        for fx, fy, fsc, ft in ((-100, 120, 0.52, "hijab"), (0, 110, 0.56, "peci"), (100, 145, 0.45, "anak")):
            draw_silhouette(c, x + fx, y + fy, fsc, ft, t, a * 0.9, "amber", "none")
        if it.get("hantu_muncul"):
            ha = cl((t - T(A, it["hantu_muncul"])) / 1.4)
            if ha > 0.01:
                draw_entity(c, x + 48, y + 60, 0.42, it.get("bentuk_hantu", "bayangan"), t, ha * 0.88, "merayap")
        if it.get("teks"):
            draw_txt(c, it["teks"], x, y + h / 2 + 56, 30, K["cream"], "horor", 700, a * 0.9)

    elif j == "teks_pamali":
        y = it.get("y", 520)
        if it.get("atas"):
            draw_txt(c, it["atas"].upper(), 540, y - 78, 28, K["amber"], "main", 700, a * 0.88, "#050507", 4, spacing=4)
        lines = wrap_txt(it.get("teks", ""), 66, 860, "horor", 700)
        for idx_l, ln in enumerate(lines):
            draw_txt(c, ln, 540, y + idx_l * 82, 66, K["cream"], "horor", 700, a, "#050507", 8)
        rw = 280 * eo(a)
        c.ln([(540 - rw, y + len(lines) * 82 - 18), (540 + rw, y + len(lines) * 82 - 18)], alpha(K["blood"], a * 0.85), 3, cam=False)

    elif j == "jam":
        x = it.get("x", 540); y = it.get("y", 480)
        fl = 0.78 + 0.22 * (1 if math.sin(t * 14) > -0.6 else 0.2)
        draw_txt(c, it.get("teks", "03:00"), x, y, 108, K["blood"], "horor", 700, a * fl, "#050507", 8)
        if it.get("sub"):
            draw_txt(c, it["sub"], x, y + 76, 30, K["sub"], "main", 600, a * 0.85, "#050507", 4)

    elif j == "kilat":
        dt = t - a0
        if 0 <= dt < 0.35:
            p = math.sin(dt / 0.35 * math.pi)
            c.rect(0, 0, W, H, (215, 232, 250, int(115 * p)), cam=False)

    elif j == "foto":
        im = img_load(it.get("file", ""))
        if im:
            w = it.get("lebar", 600); h = it.get("tinggi", 460)
            x = it.get("x", 540); y = it.get("y", 740)
            im2 = im.resize((int(w * S), int(h * S)), Image.LANCZOS)
            c.rect(x - w / 2 - 12, y - h / 2 - 12, w + 24, h + 24, alpha("#14100C", a), alpha("#3A2E25", a), 4, cam=False)
            c.paste(im2, x, y, 1.0, it.get("miring", -0.02), a * 0.92, cam=False)

# ---------- adegan, kamera merayap & foreground 3D parallax ----------
def make_scene(b, t0, t_end, idx):
    latar = b.get("latar", "rumah_kayu")
    items = b.get("isi", [])
    rim_mode = "amber" if latar in ("rumah_kayu", "lorong", "intip_pintu") else "cold"
    cam_cfg = b.get("kamera") or {}
    d_cam = cam_cfg.get("dari", [540, 960, 1.0])
    k_cam = cam_cfg.get("ke", [540, 940, 1.08])
    depan = b.get("depan", "pintu" if latar in ("rumah_kayu", "lorong") else ("tirai" if latar == "kamar_gelap" else ("daun" if latar in ("teras_kabut", "hutan_malam") else "none")))

    def fn(c, t, D):
        A = D["at"]
        u = eio(cl((t - t0) / max(1.0, t_end - t0)))
        cx = lerp(d_cam[0], k_cam[0], u)
        cy = lerp(d_cam[1], k_cam[1], u)
        cz = lerp(d_cam[2], k_cam[2], u)
        cx += math.sin(t * 0.8 + idx) * 5.0
        cy += math.cos(t * 0.65 + idx) * 4.0
        for it in items:
            if it.get("jenis") == "kilat" and it.get("getar"):
                dt = t - T(A, it.get("saat"), t0)
                if 0 <= dt < 0.55:
                    sh = (1 - dt / 0.55) * 18
                    cx += math.sin(dt * 85) * sh
                    cy += math.cos(dt * 71) * sh
        c.cam = [cx, cy, cz, 0.0]

        if latar == "rumah_kayu":
            bg_rumah_kayu(c, t, b.get("kedip_lampu", True), b.get("hujan", True),
                          b.get("kilat_jendela", True), b.get("jam_dinding", True), b.get("kursi_goyang", False))
        elif latar == "kamar_gelap":
            bg_kamar_gelap(c, t, b.get("hujan", True), b.get("kilat_jendela", True))
        elif latar == "lorong": bg_lorong(c, t)
        elif latar == "intip_pintu": bg_intip_pintu(c, t, u)
        elif latar == "close_up": bg_close_up(c, t, u, b.get("cahaya", "cold"), b.get("mata_buka", True))
        elif latar == "teras_kabut": bg_teras_kabut(c, t, b.get("hujan", False))
        elif latar == "jalan_desa": bg_jalan_desa(c, t, b.get("hujan", True))
        elif latar == "hutan_malam": bg_hutan_malam(c, t, b.get("hujan", False))
        elif latar == "layar_hp": bg_layar_hp(c, t, b.get("kamera_hp", False), b.get("hitung"))
        elif latar.startswith("gambar:"):
            im = img_load(latar.split(":", 1)[1])
            c.rect(0, 0, W, H, K["bg0"], cam=False)
            if im:
                sc_ = max(M.WL * S / im.width, H * S / im.height) * (1.03 + 0.06 * u)
                bg = im.resize((int(im.width * sc_), int(im.height * sc_)), Image.BILINEAR)
                c.paste(bg, 540, 960, 1, 0, 0.85, cam=False)
                draw_fog(c, t, 1080, "cold", 22, 0.65)
        else:
            bg_rumah_kayu(c, t)

        for it in items:
            draw_item(c, t, it, A, t0, t_end, rim_mode)

        # 3D foreground blur parallax (moves faster than camera for cinematic depth!)
        fg_tex = _TEX.get(f"fg_{depan}")
        if fg_tex and latar not in ("layar_hp", "intip_pintu", "close_up"):
            fg_sc = 1.0 + (cz - 1.0) * 1.85
            c.paste(fg_tex, W / 2 - (cx - W / 2) * 0.45, H / 2 - (cy - H / 2) * 0.45, sc=fg_sc, a=0.88, cam=False)

        c.im.alpha_composite(_TEX["vig"])
        c.im.alpha_composite(_TEX["grain"])
    return fn

def end_scene(t0):
    def fn(c, t, D):
        c.cam = [540, 960, 1.0 + 0.015 * (t - t0), 0.0]
        bg_teras_kabut(c, t)
        c.paste(_TEX["glow_cold"], 540, 520, sc=1.15, a=0.55)
        c.paste(_TEX["glow_amber"], 540, 880, sc=0.95, a=0.35)
        draw_fog(c, t, 880, "cold", 22, 0.95)
        a = eo(sg(t, t0 + 0.15, 0.65))
        if SERI:
            draw_txt(c, SERI.upper(), 540, 680, 28, K["amber"], "main", 700, a * 0.92, "#050507", 4, spacing=5)
        lines = wrap_txt(pen.get("teks", "Pernah mengalami hal serupa?"), 56, 860, "horor", 700)
        for i, ln in enumerate(lines[:3]):
            draw_txt(c, ln, 540, 790 + i * 74 + (1 - a) * 20, 56, K["cream"], "horor", 700, a, "#050507", 8)
        if pen.get("sub"):
            a2 = eo(sg(t, t0 + 0.85, 0.6))
            draw_txt(c, pen["sub"], 540, 790 + len(lines[:3]) * 74 + 45, 34, KEY_COL, "main", 700, a2, "#050507", 5)
        c.im.alpha_composite(_TEX["vig"])
    return fn

def scenes(D):
    A = D["at"]; out = []; starts = []
    for i, b in enumerate(R["bab"]):
        starts.append(0.0 if i == 0 or not b.get("mulai") else max(0.0, T(A, b["mulai"]) - 0.15))
    t_pen = T(A, pen["saat"]) - 0.2 if pen and pen.get("saat") else None
    for i, b in enumerate(R["bab"]):
        t_end = starts[i + 1] if i + 1 < len(starts) else (t_pen or D["dur"])
        tr = b.get("transisi", "fade")
        out.append((starts[i], make_scene(b, starts[i], t_end, i), {"transisi": tr}))
    if t_pen:
        out.append((t_pen, end_scene(t_pen), {"transisi": "fade"}))
    return out

# ---------- overlay khusus horor ----------
def horror_overlay(c, t, D):
    t_pen = T(D["at"], pen["saat"]) - 0.2 if pen and pen.get("saat") else None
    in_end = t_pen is not None and t >= t_pen

    if not in_end:
        lbl = SERI
        for h in D["heads"]:
            if t >= h[0] - 0.05: lbl = h[1]
        if lbl:
            draw_txt(c, lbl.upper(), 540, 190, 26, alpha(K["cream"], 0.72), "main", 600, 0.85, "#050507", 4, spacing=5)

        s = next((q for q in D["subs"] if q["s"] <= t < q["e"]), None)
        if s:
            size = 74 if M.LEBAR else 50; ys = 1640 if M.LEBAR else 1340
            ws = [htw(w[0], size, "main", 700) for w in s["w"]]
            sp = htw(" ", size, "main", 700)
            tot = sum(ws) + sp * max(0, len(ws) - 1)
            a = eo(cl((t - s["s"]) / 0.16))
            x = 540 - tot / 2
            for k, w in enumerate(s["w"]):
                nxt = s["w"][k + 1][1] if k + 1 < len(s["w"]) else s["e"]
                cur = w[1] <= t < nxt
                col = KEY_COL if (w[2] or cur) else K["cream"]
                draw_txt(c, w[0], x + ws[k] / 2, ys, size, col, "main", 800 if (w[2] or cur) else 600, a, "#040407", 9)
                x += ws[k] + sp

    if HANDLE:
        draw_txt(c, HANDLE, 540, 1780 if M.LEBAR else 1460, 34 if M.LEBAR else 24, alpha(K["sub"], 0.55), "main", 600, 0.7, "#040407", 3)

def horror_transition(old, new, p, kind, seed_=1):
    e = eio(p)
    if kind == "kedip":
        bl = Image.blend(old, new, e)
        dim = 0.55 if (0.28 < p < 0.42 or 0.58 < p < 0.72) else 1.0
        if dim < 1.0:
            dark = Image.new("RGBA", bl.size, (8, 7, 10, int((1 - dim) * 255)))
            bl.alpha_composite(dark)
        return bl
    return Image.blend(old, new, e)

def horror_thumbnail(c, lines, key, y=1360, handle=None, kcol=None):
    c.im.alpha_composite(_TEX["vig"])
    sh = Image.new("RGBA", c.im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    for yy in range(int(1020 * S), c.im.height, 4):
        k = (yy - 1020 * S) / max(1, c.im.height - 1020 * S)
        d.rectangle([0, yy, c.im.width, yy + 4], fill=(4, 5, 8, int(242 * (k ** 0.75))))
    c.im.alpha_composite(sh)
    # Never duplicate SERI if key already contains it!
    if SERI and SERI.upper() not in key.upper():
        draw_txt(c, SERI.upper(), 540, 200, 32, K["amber"], "main", 800, 0.92, "#050507", 5, spacing=6)
    yy = y - (len(lines) - 1) * 68
    for s in lines:
        sz = 108
        while htw(s, sz, "horor", 700) > 920 and sz > 54: sz -= 4
        draw_txt(c, s, 540, yy, sz, K["cream"], "horor", 700, 1.0, "#040407", 14)
        yy += sz * 1.08
    sz = 110
    while htw(key, sz, "horor", 700) > 900 and sz > 54: sz -= 4
    draw_txt(c, key, 540, yy + 22, sz, kcol or KEY_COL, "horor", 700, 1.0, "#040407", 14)
    return c

M.overlay = horror_overlay
M.transition = horror_transition
M.thumbnail = horror_thumbnail
