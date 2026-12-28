# mpweb.py — pustaka gambar Pillow untuk Gufron-Web (padanan lib.js Gufron, tanpa Chrome).
# Semua koordinat dalam kanvas logis 1080x1920 (Shorts). Internal digambar 2x lalu diperkecil (tepi halus).
# Kamera: Cv.cam = [cx, cy, zoom, rot]; semua primitif "dunia" ikut kamera, primitif HUD (cam=False) tidak.
import json, math, os
from PIL import Image, ImageDraw, ImageFont, ImageChops

W, H = 1080, 1920
def _lebar():   # "ukuran": "lebar" di rencana.json -> 16:9; adegan tetap di tengah, latar melebar ke kiri dan kanan
    try: return json.load(open("rencana.json", encoding="utf-8")).get("ukuran") == "lebar"
    except Exception: return False
LEBAR = _lebar(); WL = 3414 if LEBAR else W; OX = (WL - W) // 2; KELUAR = (1920, 1080) if LEBAR else (W, H)
S = int(os.environ.get("MP_SS", "1"))   # 1 = default skill dokumenter (cepat, tetap tajam); 2 = --halus
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.environ.get("MP_FONT") or os.path.join(os.path.dirname(HERE), "font", "Montserrat-VF.ttf")
C = dict(ink="#1B2330", white="#FFFFFF", off="#F5F5F0", cream="#F4E9D4", cream2="#EADCC0", yel="#FFC93C", orange="#FF8A3D", red="#E5484D",
         redD="#C8323A", blue="#4CC9F0", blueD="#2F6FBF", green="#5BC26A", greenD="#3E9A4E", purple="#9B7BFF", sky1="#7EC8F2", sky2="#D6F0FF",
         grass="#7CC66B", grassD="#5AA84E", sea="#2E6CC0", seaD="#245AA6", land="#F3E3C3", brown="#C17F45", brownD="#8A5530", soil="#D9965B",
         navy="#18245A", navyD="#0E1636", gray="#9AA3AE")

def cl(v, a=0.0, b=1.0): return max(a, min(b, v))
def lerp(a, b, t): return a + (b - a) * t
def eo(t): return 1 - (1 - cl(t)) ** 3
def eio(t):
    t = cl(t); return 4 * t * t * t if t < .5 else 1 - (-2 * t + 2) ** 3 / 2
def back(t):
    t = cl(t); c1 = 1.9; c3 = c1 + 1; return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2
def sg(t, a, d): return cl((t - a) / d)
def win(t, a, b, fi=0.25, fo=0.25): return sg(t, a, fi) * (1 - sg(t, b - fo, fo))

def rgb(h, a=255):
    if isinstance(h, tuple): return h if len(h) == 4 else h + (a,)
    h = h.lstrip("#"); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def mix(a, b, k):
    A, B = rgb(a), rgb(b); return tuple(int(lerp(A[i], B[i], k)) for i in range(3)) + (255,)
def alpha(col, a): c = rgb(col); return c[:3] + (int(cl(a) * c[3]),)

class _Rnd:
    def __init__(s, n): s.s = n or 1
    def __call__(s): s.s = (s.s * 16807) % 2147483647; return (s.s - 1) / 2147483646
def seed(n): return _Rnd(n)

_fc = {}; BOLD_OK = [True]
def font(size, w=900):
    k = (int(round(size * S)), w)
    if k not in _fc:
        f = ImageFont.truetype(FONT, k[0])
        try: f.set_variation_by_axes([w])
        except Exception: BOLD_OK[0] = False
        _fc[k] = f
    return _fc[k]
def tw(txt, size, w=900): return font(size, w).getlength(txt) / S

def text_img(txt, size, fill, stroke=None, sw=0, w=900, spacing=0):
    """Gambar teks ke layer RGBA (resolusi 2x). Mengembalikan (img, ukuran logis)."""
    f = font(size, w); pad = int((sw + 6) * S)
    wd = int(f.getlength(txt) + 2 * pad + len(txt) * spacing * S); ht = int(size * S * 1.5 + 2 * pad)
    im = Image.new("RGBA", (wd, ht), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fx = 0 if BOLD_OK[0] else max(1, int(size * S * 0.025))
    if spacing:
        x = pad
        for ch in txt:
            d.text((x, ht / 2), ch, font=f, fill=rgb(fill), anchor="lm", stroke_width=int(sw * S) + fx, stroke_fill=rgb(stroke or fill)); x += f.getlength(ch) + spacing * S
    else:
        d.text((wd / 2, ht / 2), txt, font=f, fill=rgb(fill), anchor="mm", stroke_width=int(sw * S) + fx if (sw or fx) else 0, stroke_fill=rgb(stroke or fill))
    return im

class Cv:
    def __init__(s, t=0.0, bg=None):
        s.t = t; s.im = Image.new("RGBA", (WL * S, H * S), rgb(bg or "#FFFFFF")); s.d = ImageDraw.Draw(s.im, "RGBA"); s.cam = [W / 2, H / 2, 1.0, 0.0]

    # ---- kamera ----
    def P(s, x, y, cam=True):
        if cam:
            cx, cy, z, r = s.cam; x, y = (x - cx) * z, (y - cy) * z
            if r: x, y = x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r)
            x, y = x + W / 2, y + H / 2
        return ((x + OX) * S, y * S)
    def Z(s, cam=True): return s.cam[2] if cam else 1.0

    # ---- primitif ----
    def poly(s, pts, fill=None, line=None, lw=4, cam=True, close=True):
        p = [s.P(-OX * 1.3 if LEBAR and x == 0 else W + OX * 1.3 if LEBAR and x == W else x, y, cam) for x, y in pts]
        if fill is not None and len(p) > 2: s.d.polygon(p, fill=rgb(fill))
        if line is not None: s.d.line(p + ([p[0]] if close else []), fill=rgb(line), width=max(1, int(lw * S * s.Z(cam))), joint="curve")
    def ell(s, x, y, rx, ry, fill=None, line=None, lw=4, cam=True):
        z = s.Z(cam); a = s.P(x - rx, y - ry, cam); b = s.P(x + rx, y + ry, cam)
        if s.cam[3] and cam: a, b = s.P(x, y, cam), s.P(x, y, cam); a = (a[0] - rx * z * S, a[1] - ry * z * S); b = (b[0] + rx * z * S, b[1] + ry * z * S)
        s.d.ellipse([min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])], fill=rgb(fill) if fill is not None else None,
                    outline=rgb(line) if line is not None else None, width=max(1, int(lw * S * z)))
    def circ(s, x, y, r, fill=None, line=None, lw=4, cam=True): s.ell(x, y, r, r, fill, line, lw, cam)
    def rect(s, x, y, w, h, fill=None, line=None, lw=4, r=0, cam=True):
        if LEBAR and (x == 0 or (x > 0 and x + w == W)):
            if x + w >= W: w += OX * 1.3
            if x == 0: x -= OX * 1.3; w += OX * 1.3
        if s.cam[3] and cam: return s.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill, line, lw, cam)
        a = s.P(x, y, cam); b = s.P(x + w, y + h, cam)
        kw = dict(fill=rgb(fill) if fill is not None else None, outline=rgb(line) if line is not None else None, width=max(1, int(lw * S * s.Z(cam))))
        if r: s.d.rounded_rectangle([a[0], a[1], b[0], b[1]], radius=r * S * s.Z(cam), **kw)
        else: s.d.rectangle([a[0], a[1], b[0], b[1]], **kw)
    def ln(s, pts, col, lw=4, cam=True):
        p = [s.P(-OX * 1.3 if LEBAR and x == 0 else W + OX * 1.3 if LEBAR and x == W else x, y, cam) for x, y in pts]; s.d.line(p, fill=rgb(col), width=max(1, int(lw * S * s.Z(cam))), joint="curve")
        for q in (p[0], p[-1]):
            r = max(1, lw * S * s.Z(cam) / 2); s.d.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill=rgb(col))
    def arc(s, x, y, r, a0, a1, col, lw=4, cam=True):
        z = s.Z(cam); c = s.P(x, y, cam); rr = r * z * S
        s.d.arc([c[0] - rr, c[1] - rr, c[0] + rr, c[1] + rr], math.degrees(a0), math.degrees(a1), fill=rgb(col), width=max(1, int(lw * S * z)))
    def paste(s, img, x, y, sc=1.0, rot=0.0, a=1.0, cam=True, anchor="c"):
        """Tempel layer RGBA (resolusi 2x dari text_img/load_img) berpusat di (x,y) dunia."""
        z = sc * s.Z(cam)
        if img.mode != "RGBA": img = img.convert("RGBA")
        if abs(z - 1) > 0.004: img = img.resize((max(1, int(img.width * z)), max(1, int(img.height * z))), Image.BILINEAR)
        r = rot - (s.cam[3] if cam else 0)
        if r: img = img.rotate(-math.degrees(r), expand=True, resample=Image.BILINEAR)
        if a < 1: img = Image.merge("RGBA", img.split()[:3] + (img.getchannel("A").point(lambda v: int(v * a)),))
        px, py = s.P(x, y, cam)
        if anchor == "c": px, py = px - img.width / 2, py - img.height / 2
        s.im.alpha_composite(img, (int(round(px)), int(round(py)))) if 0 <= px < s.im.width - 2 and 0 <= py < s.im.height - 2 else s._clip_paste(img, px, py)
    def _clip_paste(s, img, px, py):
        x0, y0 = int(round(px)), int(round(py)); sx, sy = max(0, -x0), max(0, -y0)
        if sx >= img.width or sy >= img.height or x0 >= s.im.width or y0 >= s.im.height: return
        s.im.alpha_composite(img.crop((sx, sy, min(img.width, s.im.width - x0), min(img.height, s.im.height - y0))), (x0 + sx, y0 + sy))
    def text(s, txt, x, y, size, fill="#FFFFFF", stroke=C["ink"], sw=10, w=900, sc=1.0, rot=0.0, a=1.0, cam=False, spacing=0):
        s.paste(text_img(txt, size, fill, stroke, sw, w, spacing), x, y, sc, rot, a, cam)
    def out(s): return s.im.convert("RGB").resize(KELUAR, Image.LANCZOS)

# ================= latar =================
def cloud(c, x, y, sc=1.0):
    k = sc
    for dx, dy, r in ((-48, 10, 38), (-6, -16, 46), (42, 0, 40), (0, 14, 36)): c.circ(x + dx * k, y + dy * k, r * k, "#FFFFFF")
    c.rect(x - 70 * k, y + 8 * k, 140 * k, 40 * k, "#FFFFFF")
def sun(c, x, y, t):
    for i in range(12):
        a = t * 0.25 + i * math.pi / 6
        c.poly([(x, y), (x + math.cos(a - .07) * 560, y + math.sin(a - .07) * 560), (x + math.cos(a + .07) * 560, y + math.sin(a + .07) * 560)], (255, 236, 150, 40), cam=False)
    c.circ(x, y, 78 * (1 + 0.04 * math.sin(t * 2)), C["yel"], C["ink"], 5, cam=False)
def bg_sky(c, t, ground=1180, top=None, bot=None, grass=None, grassD=None, sun_on=True):
    top, bot, grass, grassD = top or C["sky1"], bot or C["sky2"], grass or C["grass"], grassD or C["grassD"]
    G = ground
    for i in range(0, G, 20): c.rect(0, i, W, 21, mix(top, bot, i / G), cam=False)
    if sun_on: sun(c, 985, 95, t)
    R = seed(5)
    for i in range(7):
        sp = 10 + R() * 16; x = (R() * W + t * sp) % (W + 300) - 150; y = 130 + R() * min(560, G - 260); cloud(c, x, y, 0.55 + R() * 0.7)
    if G < H:
        R = seed(77); L = W + 500
        for i in range(7):
            x = (i * 190 + R() * 80 - t * 7) % L - 250; r = 120 + R() * 110; c.ell(x, G + 24, r, r, mix(grass, bot, .5), cam=False)
        c.rect(0, G, W, H - G, grass, cam=False); c.ln([(0, G), (W, G)], C["ink"], 4, cam=False)
        R = seed(9)
        for i in range(9): c.ell(R() * W, G + 40 + R() * 500, 60 + R() * 40, 22, grassD, cam=False)
def bg_cream(c, t):
    c.rect(0, 0, W, H, C["cream"], cam=False)
    for i in range(16):
        a = t * 0.12 + i * math.pi / 8
        c.poly([(540, 860), (540 + math.cos(a - .08) * 1800, 860 + math.sin(a - .08) * 1800), (540 + math.cos(a + .08) * 1800, 860 + math.sin(a + .08) * 1800)], (234, 220, 192, 190), cam=False)
def bg_navy(c, t):
    for i in range(0, H, 24): c.rect(0, i, W, 25, mix(C["navyD"], C["navy"], i / H), cam=False)
    R = seed(17)
    for i in range(90):
        x, y, r = R() * W, R() * H, 1 + R() * 2.5; c.circ(x, y, r, (255, 255, 255, int(255 * (0.4 + 0.6 * abs(math.sin(t * 1.5 + i))))), cam=False)
def bg_sunset(c, t):
    for i in range(0, H, 20):
        k = i / H; col = mix("#3B2A6B", "#E5484D", k / .45) if k < .45 else (mix("#E5484D", "#FF8A3D", (k - .45) / .3) if k < .75 else mix("#FF8A3D", "#FFC93C", (k - .75) / .25))
        c.rect(0, i, W, 21, col, cam=False)
    c.circ(480, 1150 + math.sin(t * .5) * 10, 260, (255, 224, 138, 90), cam=False)
def bg_sea(c, t, col=None):
    c.rect(-100, -100, W + 200, H + 200, col or C["sea"], cam=False); R = seed(8)
    for i in range(34):
        x = (R() * W + t * (14 + R() * 14)) % (W + 80) - 40; y = R() * H; ph = math.sin(t * 2 + i) * .25
        c.arc(x, y, 14, math.pi * (1.1 + ph * .2), math.pi * (1.9 - ph * .2), (255, 255, 255, 70), 4, cam=False)

# ================= peta (data peta.json / peta2.json) =================
class Map:
    """Proyeksi datar: P(lon,lat) -> koordinat dunia. Ganti .lon .lat .k untuk zoom ke daerah."""
    def __init__(s, lon=110.0, lat=-6.9, k=82): s.lon, s.lat, s.k = lon, lat, k
    def P(s, lon, lat): return (540 + (lon - s.lon) * s.k, 960 - (lat - s.lat) * s.k)
def draw_map(c, lands, mp, hl=None, land=None, sea=None, lw=2.5):
    """lands = daftar {id,p} dari peta*.json; hl(l)->warna sorot atau None. Poligon di luar layar dilewati."""
    for l in lands:
        pts = [mp.P(x, y) for x, y in l["p"]]
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        a, b = c.P(min(xs), min(ys)), c.P(max(xs), max(ys))
        if max(a[0], b[0]) < -20 or min(a[0], b[0]) > W * S + 20 or max(a[1], b[1]) < -20 or min(a[1], b[1]) > H * S + 20: continue
        if len(pts) > 400 and c.cam[2] < 3: pts = pts[::2]
        c.poly(pts, (hl(l) if hl else None) or land or C["land"], C["ink"], lw)
def map_dot(c, mp, lon, lat, txt, a, t, col=None, dx=0, dy=-46, size=24):
    if a <= 0: return
    x, y = mp.P(lon, lat); col = col or C["red"]
    for k in range(2):
        ph = (t * .9 + k * .5) % 1; c.circ(x, y, 14 + ph * 42, None, alpha(col, (1 - ph) * .8), 5)
    c.circ(x, y, 12 * lerp(2.2, 1, back(a)), col, C["ink"], 4)
    if txt: pill(c, x + dx, y + dy, txt, a, t, size=size)

# ================= karakter & ikon =================
def face(c, x, y, s, mood="smile", t=0.0, look=(0, 0)):
    br = math.sin(t * 3.1 + x * .013); sx, sy = s * (1 + .025 * br), s * (1 - .025 * br)
    wd = 0 if (look[0] or look[1]) else 1; lx = look[0] * 5 + wd * math.sin(t * .9 + x * .01) * 4; ly = look[1] * 4 + wd * math.sin(t * .7 + y * .01) * 2
    bl = 0.12 if ((t * .8 + x * .002) % 3.4) < .12 else 1
    f = lambda a, b: (x + a * sx, y + b * sy); ink = C["ink"]
    if mood == "sleep":
        for ex in (-26, 26): c.arc(*f(ex, 0), 9 * s, .1, math.pi - .1, ink, 5 * s)
    else:
        for ex in (-26, 26):
            c.ell(*f(ex + lx, ly), 9 * sx, 13 * sy * bl, ink)
            if bl > .5: c.circ(*f(ex + lx + 3, ly - 5), 3.5 * s, "#FFFFFF")
    for ex in (-44, 44): c.ell(*f(ex, 18), 10 * sx, 6 * sy, (255, 120, 120, 115))
    lw = 5 * s
    if mood == "grin": c.poly([f(-16, 18), f(-8, 34), f(0, 40), f(8, 34), f(16, 18)], "#7A1F2B", ink, lw)
    elif mood == "o": c.ell(*f(0, 26), 7 * sx, 10 * sy, "#7A1F2B", ink, lw)
    elif mood == "sad": c.ln([f(-13, 32), f(-6, 25), f(0, 22), f(6, 25), f(13, 32)], ink, lw)
    elif mood == "worry":
        c.ln([f(-12, 28), f(-4, 23), f(0, 28), f(4, 33), f(12, 28)], ink, lw); c.ln([f(-36, -24), f(-16, -18)], ink, 4 * s); c.ln([f(36, -24), f(16, -18)], ink, 4 * s)
    elif mood != "sleep": c.ln([f(-14, 20), f(-7, 29), f(0, 31), f(7, 29), f(14, 20)], ink, lw)
def person(c, x, y, s, t, col=None, walk=False):
    y = y - (abs(math.sin(t * 10)) * 5 if walk else abs(math.sin(t * 4 + x)) * 4) * s; sw = math.sin(t * 10) * .5 if walk else 0; ink = C["ink"]
    f = lambda a, b: (x + a * s, y + b * s)
    c.ln([f(0, -10), f(0, 24)], ink, 7 * s); c.ln([f(0, 24), f(math.sin(sw) * 16, 52)], ink, 7 * s); c.ln([f(0, 24), f(-math.sin(sw) * 16, 52)], ink, 7 * s)
    c.ln([f(0, 0), f(-16, 22)], ink, 7 * s); c.ln([f(0, 0), f(16, 22)], ink, 7 * s)
    c.rect(*f(-14, -14), 28 * s, 40 * s, col or C["orange"], ink, 4 * s, r=10 * s); c.circ(*f(0, -32), 17 * s, "#F2C9A0", ink, 4 * s)
    for e in (-6, 6): c.circ(*f(e, -33), 2.6 * s, ink)
def mountain(c, x, y, w, h, col=None, snow=True, lava=False, t=0.0):
    col = col or C["brown"]; c.poly([(x - w / 2, y), (x, y - h), (x + w / 2, y)], col, C["ink"], 5)
    if snow: c.poly([(x - w * .12, y - h * .76), (x, y - h), (x + w * .12, y - h * .76), (x + w * .04, y - h * .7), (x - w * .03, y - h * .8)], "#FFFFFF", C["ink"], 3)
    if lava:
        c.poly([(x - w * .08, y - h), (x + w * .08, y - h), (x + w * .13, y - h * .6), (x - w * .1, y - h * .55)], C["orange"], None)
        for i in range(5):
            k = (t * .8 + i * .2) % 1; c.circ(x + math.sin(i * 3) * w * .08, y - h - k * h * .5, (1 - k) * 12 + 4, C["orange"], C["ink"], 2)
def tree(c, x, y, s=1.0, t=0.0):
    sw = math.sin(t * 2 + x) * 4 * s; c.rect(x - 8 * s, y - 50 * s, 16 * s, 50 * s, C["brown"], C["ink"], 3 * s)
    c.circ(x + sw, y - 80 * s, 38 * s, C["greenD"], C["ink"], 4 * s); c.circ(x - 20 * s + sw, y - 62 * s, 28 * s, C["green"], C["ink"], 4 * s)
def arrow(c, x, y, s, ang, col=None, a=1.0):
    if a <= 0: return
    pts = [(0, -44), (34, 0), (13, 0), (13, 40), (-13, 40), (-13, 0), (-34, 0)]; ca, sa = math.cos(ang), math.sin(ang)
    c.poly([(x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s) for px, py in pts], col or C["red"], C["ink"], 5)
def check(c, x, y, s, a):
    if a <= 0: return
    c.circ(x, y, 34 * s, C["green"], C["ink"], 5); c.ln([(x - 15 * s, y), (x - 4 * s, y + 12 * s), (x + 17 * s, y - 12 * s)], "#FFFFFF", 9 * s)
def cross(c, x, y, s, a):
    if a <= 0: return
    d = 50 * s * eo(a); c.ln([(x - d, y - d), (x + d, y + d)], C["red"], 14 * s); c.ln([(x + d, y - d), (x - d, y + d)], C["red"], 14 * s)
def sparkle(c, x, y, s, t):
    pts = []
    for i in range(8):
        r = (8 if i % 2 else 24) * s * (.8 + .2 * math.sin(t * 8)); a = i / 8 * math.pi * 2 + t * 2; pts.append((x + math.cos(a) * r, y + math.sin(a) * r))
    c.poly(pts, C["yel"], C["ink"], 3)

# ================= teks & kartu =================
def pill(c, x, y, txt, a, t, bg=None, fg=None, size=32, rot=0.0, scale=1.0, still=False, dot=None, cam=True):
    if a <= 0: return
    tim = text_img(txt, size, fg or C["ink"], None, 0, 900, 1); ic = size * 1.1 if dot else 0
    pw = tim.width / S + size * .6 + ic; ph = size * 1.7; lay = Image.new("RGBA", (int((pw + 20) * S), int((ph + 24) * S)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    ox, oy = 10 * S, 6 * S
    d.rounded_rectangle([ox + 4 * S, oy + 6 * S, ox + (pw + 4) * S, oy + (ph + 6) * S], radius=ph / 2 * S, fill=rgb(C["ink"]))
    d.rounded_rectangle([ox, oy, ox + pw * S, oy + ph * S], radius=ph / 2 * S, fill=rgb(bg or C["yel"]), outline=rgb(C["ink"]), width=4 * S)
    if dot: d.ellipse([ox + size * .5 * S, oy + (ph / 2 - size * .36) * S, ox + (size * .5 + size * .72) * S, oy + (ph / 2 + size * .36) * S], fill=rgb(dot), outline=rgb(C["ink"]), width=3 * S)
    lay.alpha_composite(tim, (int(ox + (pw * S - tim.width) / 2 + ic * S / 2), int(oy + ph * S / 2 - tim.height / 2 + 2 * S)))
    sc = lerp(.4, 1, back(a)) * scale; yy = y + (0 if still else math.sin(t * 2.6 + x * .02 + y * .013) * 4)
    c.paste(lay, x, yy, sc, rot + (1 - eo(a)) * .18, cl(a * 2), cam)
def stamp(c, cx, cy, txt, a, rot=-0.1, col=None, sz=58):
    if a <= 0: return
    col = col or C["red"]; tim = text_img(txt, sz, col, None, 0, 900, 3); w = tim.width / S + 56; f = min(1, 880 / w)
    lay = Image.new("RGBA", (int((w + 20) * S), int(110 * S)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([10 * S, 9 * S, (w + 10) * S, 101 * S], radius=14 * S, fill=(255, 255, 255, 255), outline=rgb(col), width=8 * S)
    lay.alpha_composite(tim, (int((lay.width - tim.width) / 2), int(55 * S - tim.height / 2 + 4 * S)))
    c.paste(lay, cx, cy, lerp(2.0, 1, eo(a)) * f, rot, cl(a * 2), cam=False)
def card(c, x, y, w, h, a, t, bg="#FFFFFF", rot=0.0, cam=False):
    if a <= 0: return
    c.rect(x + 6, y + 9, w, h, C["ink"], None, r=26, cam=cam); c.rect(x, y, w, h, bg, C["ink"], 5, r=26, cam=cam)

def load_img(path, w=None, h=None):
    """Gambar unggahan user (png/jpg/webp) -> layer RGBA 2x; isi w atau h (ukuran logis)."""
    im = Image.open(path).convert("RGBA")
    if w and not h: h = im.height * w / im.width
    if h and not w: w = im.width * h / im.height
    return im.resize((int(w * S), int(h * S)), Image.LANCZOS) if w else im

# ================= overlay (headline, subtitle, watermark, stamp) =================
def _seg(txt):
    import re
    return [(p[1:-1], True) if p.startswith("[") else (p, False) for p in re.findall(r"\[[^\]]+\]|[^\[\]]+", txt)]
def headline(c, t, heads):
    i = -1
    for j, h in enumerate(heads):
        if t >= h[0] - .05: i = j
    if i < 0 or heads[i][1] == "": return
    h = heads[i]; cols = h[2] if len(h) > 2 and h[2] else [C["yel"]]; words = []; ki = 0
    for s, k in _seg(h[1]):
        col = C["white"]
        if k: col = cols[min(ki, len(cols) - 1)]; ki += 1
        for w in s.split(" "):
            if not w: continue
            if all(ch in "?!.,:" for ch in w) and words: words[-1][0] += w
            else: words.append([w, col])
    lines = [[]]; lw = 0; sp = tw(" ", 74)
    for w in words:
        ww = tw(w[0], 74)
        if lw + ww > 860 and lines[-1]: lines.append([]); lw = 0
        lines[-1].append(w); lw += ww + sp
    cy = 250 + math.sin(t * 2.2) * 3; j = 0
    for li, ln in enumerate(lines):
        total = sum(tw(w[0], 74) for w in ln) + sp * (len(ln) - 1); x = 480 - total / 2; y = cy + (li - (len(lines) - 1) / 2) * 84
        for w in ln:
            ww = tw(w[0], 74); aw = sg(t, h[0] - .05 + j * .07, .26); key = w[1] != C["white"]; j += 1
            if aw > 0:
                s = lerp(.15, 1, back(aw)) * (1 + .04 * math.sin(t * 5 + j) if key else 1)
                c.text(w[0], x + ww / 2, y - (1 - eo(aw)) * 40, 74, w[1], C["ink"], 15, sc=s, rot=(1 - eo(aw)) * (.3 if j % 2 else -.3), a=cl(aw * 3))
            x += ww + sp
def subs(c, t, SUBS):
    s = next((q for q in SUBS if q["s"] <= t < q["e"]), None)
    if not s: return
    size = 60; ws = [tw(w[0], size) for w in s["w"]]; sp = tw(" ", size); tot = sum(ws) + sp * (len(ws) - 1); a = eo((t - s["s"]) / .1)
    x = 480 - tot / 2; sc = .92 + .08 * a
    for k, w in enumerate(s["w"]):   # semua kata tampil; kata yang sedang diucapkan kuning + melompat; kata kunci kuning tetap
        nxt = s["w"][k + 1][1] if k + 1 < len(s["w"]) else s["e"]; cur = w[1] <= t < nxt
        col = C["yel"] if (w[2] or cur) else C["white"]; pop = 1.0 + (.12 * math.sin(cl((t - w[1]) / .18) * math.pi) if cur else 0)
        cx = 480 + (x + ws[k] / 2 - 480) * sc
        c.text(w[0], cx, 1240, size, col, C["ink"], 12, sc=sc * pop, cam=False)
        x += ws[k] + sp
WM_POS = [(30, 34), (560, 34), (30, 700), (560, 700), (30, 1000), (560, 1000)]
def watermark(c, t, every=7.0, name="@namachannelkamu"):
    k = int(t // every); ph = (t % every)
    a = min(cl(ph / .4), cl((every - ph) / .4)); x, y = WM_POS[k % len(WM_POS)]
    if a <= 0: return
    tim = text_img(name, 22, "#FFFFFF", None, 0, 800); w = tim.width / S + 66
    lay = Image.new("RGBA", (int((w + 4) * S), int(44 * S)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([0, 0, w * S, 40 * S], radius=20 * S, fill=(27, 35, 48, 140)); lay.alpha_composite(tim, (int((w * S - tim.width) / 2), int(20 * S - tim.height / 2)))
    c.paste(lay, x + w / 2, y + 20, 1, 0, a * .92, cam=False)
def overlay(c, t, D):
    headline(c, t, D["heads"])
    for st in D["stamps"]:   # [waktu, teks, warna, cx, cy, rot, durasi]
        a = sg(t, st[0], .3) * (1 - sg(t, st[0] + st[6], .25)) if len(st) > 6 else sg(t, st[0], .3)
        stamp(c, st[3], st[4], st[1], a, st[5], st[2])
    subs(c, t, D["subs"]); watermark(c, t)

# ================= kamera otomatis & runner adegan =================
def auto_cam(c, t, D, base=(540, 960, 1.0), push=0.0, t0=0.0, punch=0.05):
    """Punch-zoom tiap ganti headline + dorong pelan sepanjang adegan. Dipanggil di awal fungsi adegan."""
    z = base[2] * (1 + push * (t - t0))
    for h in D["heads"]:
        d = t - h[0]
        if 0 <= d < .6: z *= 1 + punch * math.exp(-d * 7) * math.cos(d * 9)
    c.cam = [base[0], base[1], z, 0.0]
TRANS = ["whip_kiri", "zoom", "whip_atas", "whip_kanan", "zoom"]
def _zoomed(im, z):
    if z <= 1.001: return im
    w, h = im.size; return im.resize((int(w * z), int(h * z)), Image.BILINEAR).crop((int((w * z - w) / 2), int((h * z - h) / 2), int((w * z - w) / 2) + w, int((h * z - h) / 2) + h))
def transition(old, new, p, kind, seed_=1):
    """Gabungkan dua frame (RGBA 2x) pada progres p 0..1. kind: whip_kiri/whip_kanan/whip_atas/zoom/fade."""
    e = eio(p); w, h = new.size
    if kind in ("whip_kiri", "whip_kanan", "whip_atas"):
        sx = -1 if kind == "whip_kiri" else 1; out = Image.new("RGBA", new.size, rgb(C["ink"]))
        if kind == "whip_atas": out.paste(old, (0, int(-h * e))); out.paste(new, (0, int(h * (1 - e))))
        else: out.paste(old, (int(sx * w * e), 0)); out.paste(new, (int(-sx * w * (1 - e)), 0))
        v = math.sin(e * math.pi); d = ImageDraw.Draw(out, "RGBA"); R = seed(seed_ * 13 + 1)
        for k in range(14):   # garis kecepatan
            L = (200 + R() * 400) * S; lw = int((4 + R() * 8) * S); x, y = R() * w, R() * h
            if kind == "whip_atas": d.line([(x, y), (x, y + L)], fill=(255, 255, 255, int(140 * v)), width=lw)
            else: d.line([(x, y), (x + L, y)], fill=(255, 255, 255, int(140 * v)), width=lw)
        return out
    if kind == "zoom":
        a = _zoomed(old, 1 + e * .5); b = _zoomed(new, 1 + (1 - e) * .25); out = Image.blend(a, b, e)
        fl = Image.new("RGBA", out.size, (255, 255, 255, int(90 * math.sin(e * math.pi)))); out.alpha_composite(fl); return out
    return Image.blend(old, _zoomed(new, 1 + (1 - eo(p)) * .06), eo(p))
def run_scenes(t, SC, D, trans=0.34, ov=True):
    """SC = [(t_mulai, fn(c,t,D)[, opsi])]; opsi {'transisi': whip_kiri/whip_kanan/whip_atas/zoom/fade}. Mengembalikan Cv."""
    i = 0
    for k, s in enumerate(SC):
        if t >= s[0]: i = k
    c = Cv(t); SC[i][1](c, t, D)
    if i > 0 and t - SC[i][0] < trans:
        p = (t - SC[i][0]) / trans; prev = Cv(t); SC[i - 1][1](prev, t, D)
        kind = (SC[i][2].get("transisi") if len(SC[i]) > 2 and SC[i][2] else None) or TRANS[i % len(TRANS)]
        c.im = transition(prev.im, c.im, p, kind, i); c.d = ImageDraw.Draw(c.im, "RGBA")
    c.cam = [W / 2, H / 2, 1.0, 0.0]
    if ov: overlay(c, t, D)
    return c

def thumbnail(c, lines, key, y=760, handle="@namachannelkamu", kcol="#FFC93C"):
    """Thumbnail Shorts 1080x1920: adegan tanpa headline/subtitle + gradasi gelap + judul besar + pil kata kunci."""
    sh = Image.new("RGBA", c.im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    top, bot = int((y - 330) * S), int((y + 300) * S)
    for yy in range(top, bot, 4):   # gradasi lembut di belakang teks
        k = 1 - abs((yy - (top + bot) / 2) / ((bot - top) / 2)); sd.rectangle([0, yy, c.im.width, yy + 4], fill=(10, 14, 24, int(150 * k)))
    c.im.alpha_composite(sh)
    c.text(handle, 540, 90, 34, "#FFFFFF", "#0A0E18", 6, w=800, cam=False)
    yy = y - (len(lines) - 1) * 80
    for s in lines:
        sz = 128
        while tw(s, sz) > 940 and sz > 60: sz -= 4
        c.text(s, 540, yy, sz, "#F5F5F0", "#14181D", 22, cam=False); yy += sz * 1.05
    sz = 130
    while tw(key, sz) > 800 and sz > 60: sz -= 4
    w = tw(key, sz) + 90; h = sz * 1.35; cy = yy + h * .45
    c.rect(540 - w / 2 + 8, cy - h / 2 + 12, w, h, (0, 0, 0, 90), None, 0, r=28, cam=False)
    c.rect(540 - w / 2, cy - h / 2, w, h, kcol, None, 0, r=28, cam=False)
    c.text(key, 540, cy + 6, sz, "#14181D", None, 0, cam=False)
    return c

