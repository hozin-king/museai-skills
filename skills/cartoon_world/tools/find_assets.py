"""Find free CC0 3D models and ground textures for a scene, by plain words.

Searches Poly Haven (all CC0, real-world sizes in the metadata) and poly.pizza (only models marked
"Public Domain (CC0)" are kept, CC-BY is dropped). For every word you get the best candidates with a thumbnail,
real size where known, license and download link, plus one contact sheet image to look at before choosing.

usage:
  python find_assets.py --words "barrel, rope coil, fishing net, lantern, wooden dock, anchor" --out hunt
  python find_assets.py --words "..." --tex "wet sand, wooden planks" --out hunt --per 6

writes:
  hunt/candidates.json   every candidate per word (source, id, name, license, size_m, thumb, page)
  hunt/sheet_N.jpg       contact sheets, 8 words per image: one row per word, thumbnails with short ids, to choose by eye
  hunt/picks.json        template for your choice: copy the ids you want into it, then run fetch_assets.py
needs: Python 3.9+, curl on PATH, Pillow (pip install pillow) for the sheet
"""
import argparse, io, json, os, re, subprocess, sys, urllib.parse

UA = "Mozilla/5.0 (cartoon-world asset finder)"


def get(url, binary=False):
    r = subprocess.run(["curl", "-sS", "-L", "--retry", "4", "--retry-all-errors", "-A", UA, url], capture_output=True)
    return r.stdout if binary else r.stdout.decode("utf8", "ignore")


def cache_json(path, url):
    if os.path.exists(path):
        return json.load(open(path, encoding="utf-8"))
    d = json.loads(get(url))
    json.dump(d, open(path, "w", encoding="utf-8"))
    return d


def words_of(s):
    return [w for w in re.split(r"[^a-z0-9]+", s.lower()) if len(w) > 1]


def ph_score(query, aid, a):
    q = words_of(query)
    name = words_of(a.get("name", "") + " " + aid)
    tags = set(words_of(" ".join(a.get("tags", []) + a.get("categories", []))))
    s = 0
    for w in q:
        if w in name: s += 3
        elif any(n.startswith(w) or w.startswith(n) for n in name if len(n) > 3): s += 2
        if w in tags: s += 1.5
    if s and all(w in name or w in tags for w in q): s += 2
    return s


def search_polyhaven(query, kind, cache_dir, per):
    t = "models" if kind == "model" else "textures"
    allp = cache_json(os.path.join(cache_dir, f"ph_{t}.json"), f"https://api.polyhaven.com/assets?t={t}")
    hits = sorted(((ph_score(query, k, v), k, v) for k, v in allp.items()), key=lambda x: -x[0])
    out = []
    for s, k, v in hits[:per]:
        if s <= 0: break
        dims = v.get("dimensions")
        out.append({
            "source": "polyhaven", "id": k, "name": v.get("name", k), "license": "CC0", "score": round(s, 1),
            # models: width, height, depth in meters (Poly Haven stores Z-up); textures: one tile, width x height
            "size_m": None if not dims else ([round(dims[0] / 1000, 2), round(dims[2] / 1000, 2), round(dims[1] / 1000, 2)]
                                            if len(dims) >= 3 else [round(d / 1000, 2) for d in dims]),
            "thumb": f"https://cdn.polyhaven.com/asset_img/thumbs/{k}.png?width=256&height=256",
            "page": f"https://polyhaven.com/a/{k}", "kind": kind,
        })
    return out


def cached(url, cache_dir):
    import hashlib
    p = os.path.join(cache_dir, "pp_" + hashlib.md5(url.encode()).hexdigest() + ".html")
    if os.path.exists(p): return open(p, encoding="utf-8").read()
    h = get(url)
    open(p, "w", encoding="utf-8").write(h)
    return h


def is_cc0(page):
    lic = re.search(r'"Licence":"([^"]+)"', page)
    return ("CC0" in lic.group(1)) if lic else ("Public Domain (CC0)" in page)


def search_polypizza(query, per, cache_dir):
    h = cached("https://poly.pizza/search/" + urllib.parse.quote(query), cache_dir)
    seen, items = set(), []
    for m in re.finditer(r'href="/m/([A-Za-z0-9]{8,14})"><div class="MuiCardMedia-root" title="([^"]*)".*?<img src="([^"]+)"', h, re.S):
        mid, title, thumb = m.groups()
        if mid in seen: continue
        seen.add(mid)
        items.append((mid, title, thumb))
    out = []
    for mid, title, thumb in items[: per * 3]:  # many are CC-BY, look further to fill the row with CC0
        page = cached(f"https://poly.pizza/m/{mid}", cache_dir)
        if not is_cc0(page):
            continue
        glb = re.search(r"https://static\.poly\.pizza/[a-f0-9-]+\.glb", page)
        author = re.search(r'"Creator":\{"Username":"([^"]+)"', page)
        out.append({
            "source": "polypizza", "id": mid, "name": title, "license": "CC0", "size_m": None,
            "author": author.group(1) if author else "", "thumb": thumb, "glb": glb.group(0) if glb else None,
            "page": f"https://poly.pizza/m/{mid}", "kind": "model",
        })
        if len(out) >= per: break
    return out


def sheet(rows, path):
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("Pillow is not installed, skipping sheet.jpg (pip install pillow)")
        return
    T, pad, lab = 200, 8, 210
    cols = max([len(c) for _, c in rows] + [1])
    W, H = lab + cols * (T + pad), len(rows) * (T + 34 + pad) + pad
    im = Image.new("RGB", (W, max(H, 60)), (24, 24, 28))
    d = ImageDraw.Draw(im)
    try:
        f = ImageFont.truetype("arial.ttf", 15); fs = ImageFont.truetype("consola.ttf", 13)  # monospace: I and l differ
    except OSError:
        f = fs = ImageFont.load_default()
    y = pad
    for word, cands in rows:
        d.text((pad, y + T // 2 - 8), word[:26], fill=(240, 240, 240), font=f)
        for i, c in enumerate(cands):
            x = lab + i * (T + pad)
            try:
                t = Image.open(io.BytesIO(get(c["thumb"], True))).convert("RGB")
                t.thumbnail((T, T)); im.paste(t, (x + (T - t.width) // 2, y + (T - t.height) // 2))
            except Exception:
                d.rectangle([x, y, x + T, y + T], outline=(90, 90, 90))
            tag = f'{c["num"]}  ' + ("PH " if c["source"] == "polyhaven" else "PP ") + c["id"]
            sz = c.get("size_m")
            d.text((x, y + T + 2), tag[:30], fill=(120, 200, 255), font=fs)
            info = ((f"tile {sz[0]} m" if c.get("kind") == "texture" else
                     f"{sz[0]}x{sz[1]}x{sz[2]} m (WxHxD)" if len(sz) >= 3 else f"{sz[1]} m tall") if sz else c["name"])
            d.text((x, y + T + 17), info[:30], fill=(190, 190, 190), font=fs)
        y += T + 34 + pad
    im.save(path, quality=88)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--words", required=True, help="comma separated things to find, in English")
    ap.add_argument("--tex", default="", help="comma separated ground or wall surfaces (Poly Haven textures)")
    ap.add_argument("--out", default="hunt")
    ap.add_argument("--per", type=int, default=5, help="candidates per word and source")
    ap.add_argument("--no-polypizza", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    cache = os.path.join(a.out, ".cache"); os.makedirs(cache, exist_ok=True)
    res, rows = {}, []
    print("searching (about 5 s per word for poly.pizza, cached on the next run)", flush=True)
    for w in [x.strip() for x in a.words.split(",") if x.strip()]:
        c = search_polyhaven(w, "model", cache, a.per)
        if not a.no_polypizza:
            c += search_polypizza(w, a.per, cache)
        res[w] = c; rows.append((w, c))
        print(f"{len(rows)}. {w}: {len(c)} candidates", flush=True)
    for w in [x.strip() for x in a.tex.split(",") if x.strip()]:
        c = search_polyhaven(w, "texture", cache, a.per)
        for x in c:
            x["thumb"] = f"https://cdn.polyhaven.com/asset_img/thumbs/{x['id']}.png?width=256&height=256"
        res["tex: " + w] = c; rows.append(("tex: " + w, c))
        print(f"{len(rows)}. tex {w}: {len(c)} candidates", flush=True)
    for r, (w, cands) in enumerate(rows, 1):  # number every thumbnail: "3.2" = word 3, candidate 2
        for k, c in enumerate(cands, 1): c["num"] = f"{r}.{k}"
    json.dump(res, open(os.path.join(a.out, "candidates.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    picks = os.path.join(a.out, "picks.json")
    if not os.path.exists(picks):  # a draft: the first candidate of every word; edit it after looking at the sheets
        key = lambda w: re.sub(r"[^a-z0-9]+", "_", w.lower().replace("tex: ", "")).strip("_")
        draft = {"models": [], "textures": []}
        for w, cands in rows:
            if not cands: continue
            c = cands[0]
            if w.startswith("tex: "):
                draft["textures"].append({"key": key(w), "id": c["id"], "res": "2k", "repeat": 4, "num": c["num"]})
            else:
                m = {"key": key(w), "source": c["source"], "id": c["id"], "num": c["num"]}
                m["height_m"] = c["size_m"][1] if c.get("size_m") else None
                draft["models"].append(m)
        json.dump(draft, open(picks, "w", encoding="utf-8"), indent=1)
    pages = [rows[i:i + 8] for i in range(0, len(rows), 8)]  # 8 rows per image, so an image viewer can read it
    for n, pg in enumerate(pages, 1):
        sheet(pg, os.path.join(a.out, f"sheet_{n}.jpg"))
    print("done:", os.path.join(a.out, "candidates.json"), f"{len(pages)} sheet(s): sheet_1.jpg ...")


if __name__ == "__main__":
    sys.exit(main())
