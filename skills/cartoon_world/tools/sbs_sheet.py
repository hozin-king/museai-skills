"""Side-by-side review sheet: top row = your test frames, bottom row = benchmark frames, same height.

usage: python tools/sbs_sheet.py review.jpg --ours out/harbor/element-0.jpeg out/harbor/element-1.jpeg
                                 [--ref benchmark/w3_neon_city_4s.jpg ...] [--h 540]
Without --ref it takes one frame of each benchmark world.
"""
import glob, os, sys
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[1:]
out, rows, cur, h = args[0], {"--ours": [], "--ref": []}, None, 540
i = 1
while i < len(args):
    a = args[i]
    if a in rows: cur = a
    elif a == "--h": h = int(args[i + 1]); i += 1
    else: rows[cur].append(a)
    i += 1
if not rows["--ref"]:
    rows["--ref"] = sorted(glob.glob(os.path.join(HERE, "..", "benchmark", "*_4s.jpg")))


def row(paths, label):
    ims = [Image.open(p).convert("RGB") for p in paths]
    ims = [im.resize((round(im.width * h / im.height), h), Image.LANCZOS) for im in ims]
    r = Image.new("RGB", (sum(im.width for im in ims) + 8 * (len(ims) - 1), h + 30), (20, 20, 24))
    ImageDraw.Draw(r).text((8, 8), label, fill=(230, 230, 230))
    x = 0
    for im in ims:
        r.paste(im, (x, 30)); x += im.width + 8
    return r


a, b = row(rows["--ours"], "OURS"), row(rows["--ref"], "BENCHMARK")
sheet = Image.new("RGB", (max(a.width, b.width), a.height + b.height + 8), (20, 20, 24))
sheet.paste(a, (0, 0)); sheet.paste(b, (0, a.height + 8))
sheet.save(out, quality=90)
print(out)
