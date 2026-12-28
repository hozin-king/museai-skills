"""List the parts inside a downloaded model: names, sizes and offsets of top-level nodes.

Use it before placeSub() or buildFacade() (which take node names), and to see where a model's real ground or
waterline is (a ship's hull goes below the water, a pier's posts go below the deck).

usage: python tools/kit_info.py engine/public/assets/ph/modular_fire_escape/modular_fire_escape_1k.gltf [--filter wall_]
       python tools/kit_info.py engine/public/assets/pp/ship.glb
prints: one line per top-level node: name, size x/y/z (model units, Y up), min/max Y, centre.
"""
import json, struct, sys, os
import numpy as np


def load(path):
    if path.lower().endswith(".glb"):
        b = open(path, "rb").read()
        jlen = struct.unpack_from("<I", b, 12)[0]
        g = json.loads(b[20:20 + jlen])
        off = 20 + jlen
        blen = struct.unpack_from("<I", b, off)[0]
        bins = {0: b[off + 8: off + 8 + blen]}
    else:
        g = json.load(open(path, encoding="utf-8"))
        base = os.path.dirname(path)
        bins = {i: open(os.path.join(base, bf["uri"]), "rb").read() for i, bf in enumerate(g.get("buffers", [])) if "uri" in bf}
    return g, bins


def mat(n):
    if "matrix" in n: return np.array(n["matrix"], float).reshape(4, 4).T
    t = np.eye(4)
    s = np.diag(list(n.get("scale", [1, 1, 1])) + [1])
    x, y, z, w = n.get("rotation", [0, 0, 0, 1])
    r = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w), 0],
                  [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w), 0],
                  [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y), 0], [0, 0, 0, 1]])
    t[:3, 3] = n.get("translation", [0, 0, 0])
    return t @ r @ s


def mesh_box(g, mi):
    lo, hi = np.full(3, np.inf), np.full(3, -np.inf)
    for p in g["meshes"][mi]["primitives"]:
        acc = g["accessors"][p["attributes"]["POSITION"]]
        if "min" in acc:
            lo = np.minimum(lo, acc["min"]); hi = np.maximum(hi, acc["max"])
    return lo, hi


def node_box(g, ni, parent):
    n = g["nodes"][ni]
    m = parent @ mat(n)
    lo, hi = np.full(3, np.inf), np.full(3, -np.inf)
    if "mesh" in n:
        a, b = mesh_box(g, n["mesh"])
        if np.isfinite(a).all():
            for c in [(x, y, z) for x in (a[0], b[0]) for y in (a[1], b[1]) for z in (a[2], b[2])]:
                v = m @ np.array([*c, 1.0])
                lo = np.minimum(lo, v[:3]); hi = np.maximum(hi, v[:3])
    for ch in n.get("children", []):
        a, b = node_box(g, ch, m)
        lo = np.minimum(lo, a); hi = np.maximum(hi, b)
    return lo, hi


def main():
    path = sys.argv[1]
    flt = sys.argv[sys.argv.index("--filter") + 1] if "--filter" in sys.argv else ""
    g, _ = load(path)
    scene = g["scenes"][g.get("scene", 0)]
    roots = scene["nodes"]
    # a single wrapper node: list its children instead (that is what three.js scene.children shows after load)
    if len(roots) == 1 and g["nodes"][roots[0]].get("children") and "mesh" not in g["nodes"][roots[0]]:
        top, pm = g["nodes"][roots[0]]["children"], mat(g["nodes"][roots[0]])
    else:
        top, pm = roots, np.eye(4)
    all_lo, all_hi = np.full(3, np.inf), np.full(3, -np.inf)
    print(f"{'name':44s} {'size x':>8s} {'size y':>8s} {'size z':>8s} {'minY':>8s} {'maxY':>8s}  centre")
    for ni in top:
        lo, hi = node_box(g, ni, pm)
        all_lo, all_hi = np.minimum(all_lo, lo), np.maximum(all_hi, hi)
        name = g["nodes"][ni].get("name", f"node{ni}")
        if flt and flt not in name: continue
        if not np.isfinite(lo).all(): print(f"{name:44s} (no mesh)"); continue
        s, c = hi - lo, (hi + lo) / 2
        print(f"{name[:44]:44s} {s[0]:8.2f} {s[1]:8.2f} {s[2]:8.2f} {lo[1]:8.2f} {hi[1]:8.2f}  ({c[0]:.2f}, {c[1]:.2f}, {c[2]:.2f})")
    s = all_hi - all_lo
    print(f"\nwhole model: size {s[0]:.2f} x {s[1]:.2f} x {s[2]:.2f}, Y from {all_lo[1]:.2f} to {all_hi[1]:.2f}, {len(top)} parts")


if __name__ == "__main__":
    main()
