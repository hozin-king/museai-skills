"""Offline previs. Cast orthographic rays against boxes, cylinders and spheres."""
import argparse
import json
from math import sin, cos, pi, ceil
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

import numpy as np

W, H, FPS = 378, 672, 12
COLORS = ["#FF784A", "#23BDA6", "#8D77E4", "#F5B631"]
POSES = ("idle", "walk", "jump", "wave", "point", "shock")
PROPS = ("none", "ball", "coin", "box")


def rgb(code):
    return np.array(list(bytes.fromhex(code[1:])), dtype=np.float32)


def turn(axis, angle):
    a = np.eye(3, dtype=np.float32)
    x, y = (axis+1) % 3, (axis+2) % 3
    a[x, x] = a[y, y] = cos(angle)
    a[y, x], a[x, y] = sin(angle), -sin(angle)
    return a


def compose(left, right):
    # Use direct 3x3 products even on systems with multi-threaded BLAS.
    return np.einsum("ij,jk->ik", left, right)


def portrait(x, y, z, mood):
    front = z > 0
    eye = ((abs(x)-.36)/.085)**2 + ((y-.11)/.21)**2 < 1
    if mood == "shock":
        mouth = (x/.15)**2 + ((y+.37)/.25)**2 < 1
    else:
        mouth = (abs(x) < .29) & (abs(y+.42-1.85*x*x) < .065)
    return (eye | mouth) & front


class Camera:
    # World axes are right, up, towards the viewer. Depth increases towards the lens.
    def __init__(self, duo, wide):
        self.scale = H / ((22.9 if wide else 19) if duo else (14.4 if wide else 11.5))
        self.focus = np.array([0, 3.4 if duo or wide else 3.05, 0])
        self.view = turn(0, .16)
        self.depth = np.full((H, W), -1000, dtype=np.float32)
        sky = np.linspace(rgb("#67BCEB"), rgb("#F7FEFF"), H//2)
        self.color = np.empty((H, W, 3), dtype=np.float32)
        self.color[:H//2] = sky[:, None]
        self.color[H//2:] = sky[-1]

    def draw(self, center, size, color, rotation=np.eye(3), shape="box", mood=None):
        # Transform the rays into unit object space, clipped to the projected bounds.
        center = (self.view @ (center-self.focus))*self.scale
        cx, cy, cz = center+[W/2, 0, 0]
        cy = H/2-cy
        radii = np.array(size)*self.scale/2
        r = compose(self.view, rotation)
        rx, ry, _ = np.abs(r) @ radii
        left, right = max(0, int(cx-rx)), min(W, ceil(cx+rx))
        top, bottom = max(0, int(cy-ry)), min(H, ceil(cy+ry))
        if left >= right or top >= bottom:
            return
        X = np.arange(left, right, dtype=np.float32)[None, :] - np.float32(cx)
        Y = np.float32(cy) - np.arange(top, bottom, dtype=np.float32)[:, None]
        matrix = np.array(r/radii, dtype=np.float32)
        origin = [X*i + Y*j for i, j in matrix[:2].T]
        direction = matrix[2]
        shade = np.array([-.36, .62, .69]) @ r
        low, high = -np.inf, np.inf
        light = .86
        if shape != "box":
            axes = [0, 1, 2] if shape == "ball" else [0, 2]
            a = max(sum(direction[i]**2 for i in axes), 1e-12)
            b = sum(direction[i]*origin[i] for i in axes)
            c = sum(origin[i]**2 for i in axes)-1
            disc = b*b-a*c
            root = np.sqrt(np.maximum(0, disc))
            low = np.where(disc >= 0, (-b-root)/a, np.inf)
            high = (-b+root)/a
            light = .66+.45*sum((origin[i]+high*direction[i])*shade[i] for i in axes)
        for i in ([0, 1, 2] if shape == "box" else [1] if shape == "tube" else []):
            p, d = origin[i], direction[i]
            if abs(d) < 1e-7:
                low = np.where(abs(p) <= 1, low, np.inf)
                continue
            far = (np.sign(d)-p)/d
            light = np.where(far < high, .76+.37*np.sign(d)*shade[i], light)
            high = np.minimum(high, far)
            low = np.maximum(low, (-np.sign(d)-p)/d)
        depth = self.depth[top:bottom, left:right]
        mask = (low <= high) & (high+cz > depth)
        if not mask.any():
            return
        depth[mask] = (high+cz)[mask]
        pixels = self.color[top:bottom, left:right]
        pixels[mask] = rgb(color)*np.clip(light[mask, None], .48, 1.13)
        if mood:
            point = [p+d*high for p, d in zip(origin, direction)]
            pixels[mask & portrait(*point, mood)] = rgb("#241D35")

    def town(self):
        self.draw([0, -.15, 16], [40, .3, 72], "#BFE1DA")
        for i in range(-5, 6):
            self.draw([i*2, .001, 16], [.025, .002, 48], "#91C5C5")
            self.draw([0, .001, i*4], [18, .002, .055], "#91C5C5")
        for i in (11, 28):
            self.draw([0, .002, i], [40, .002, 13], "#86C0BA")
            for j in range(-4, 5):
                self.draw([j*3, .005, i], [1.65, .002, .72], "#FFE7A4")
        for i, (height, paint) in enumerate(zip([6, 4, 7, 5], ["#F29B69", "#71C1C3", "#FFCA74", "#EE887C"])):
            x = (i-1.5)*4.4
            self.draw([x, height/2, -12], [4.15, height, 3], paint)
            self.draw([x, height, -12], [4.35, .3, 3.25], "#FFF2D0")
            for y in range(1, height, 2):
                for xx in (x-1, x+1):
                    self.draw([xx, y, -10.4], [1.15, 1.25, .22], "#5685A0")
                    self.draw([xx, y-.54, -10.2], [1.45, .16, .5], "#FFF7E2")
        for x, y in [(-3, 9), (3.8, 10.5)]:
            self.draw([x, y, -18], [4.5, .56, .6], "#FFFFFF")
            self.draw([x+.3, y+.51, -18], [1.9, .53, .6], "#FFFFFF")
        self.draw([0, .15, -6], [30, .3, 4], "#7ACA93")
        for x in [-5, -2.7, 2.9, 5.8]:
            self.draw([x, 1.4, -6], [.44, 2.8, .44], "#98684D")
            self.draw([x, 2.95, -6], [2.2, 2.6, 2.1], "#45AE78", turn(1, x))
            self.draw([x, 4.1, -6], [1.5, 1.2, 1.6], "#90DC75", turn(1, x))


def actor(camera, index, shirt, x, pose, prop, u, time):
    skin = ["#FFCB96", "#D18F63", "#FFD5A6", "#A66546"][index % 4]
    phase = time*2*pi
    beat = sin(pi*u)
    walking = pose == "walk"
    step = sin(phase*1.45)*.45 if walking else 0
    height = 4*u*(1-u)*1.32 if pose == "jump" else 0
    x += (.8*u-.4) if walking else 0
    lift = max(0, 2*cos(step)+.45*abs(sin(step))-2)
    camera.draw([x, .01, 0], [3.45-height*.6, .008, 2.4], "#82ADA9", shape="tube")
    base = np.array([x, height+lift, 0])
    facing = turn(1, (-.28 if x > .5 else .28)+.055*sin(phase))
    bob = .035*(1+sin(phase*1.5))
    hair = ["#34293E", "#743C2E", "#252740"][index % 3]

    def part(position, size, color, joint=np.eye(3), **kwargs):
        camera.draw(base+facing@position, size, color, compose(facing, joint), **kwargs)

    part([0, 3+bob, 0], [2, 2, 1], shirt)
    part([-.43, 3.28+bob, .51], [.48, .22, .04], "#FFF5CA")
    head = compose(turn(1, .18*sin(phase)), turn(2, beat*(.17 if pose == "shock" else .04)))
    center = np.array([0, 4.5+bob, 0])
    part(center, [1.58, 1.06, 1.54], skin, head, shape="tube", mood=pose)
    part(center+head@[0, .52, 0], [1.68, .42, 1.62], hair, head, shape="tube")
    side = -1 if index % 2 else 1
    part(center+head@[side*.24, .57, .6], [1.18, .39, .45], hair, compose(head, turn(2, side*.22)))
    for sign in (-1, 1):
        leg = turn(0, sign*step)
        hip = np.array([sign*.505, 2, 0])
        part(hip+leg@[0, -.92, 0], [.98, 1.84, .91], "#374368", leg)
        part(hip+leg@[0, -1.92, 0], [.98, .16, .91], "#F3544A", leg)
        swing = .035*(1+cos(phase))
        if pose in ("shock", "jump"):
            swing = beat*1.65
        if sign == 1 and pose in ("wave", "point"):
            swing = (2.25+.25*sin(phase*2)) if pose == "wave" else 1.52
        arm = compose(turn(2, sign*swing), turn(0, -sign*step))
        shoulder = np.array([sign*1.53, 3.67+bob, 0])
        part(shoulder+arm@[0, -.44, 0], [.95, 1.54, .96], shirt, arm)
        part(shoulder+arm@[0, -1.44, 0], [.95, .46, .96], skin, arm)
    if prop != "none":
        p = [x, 6.69+height+.14*sin(phase), 0]
        if prop == "coin":
            camera.draw(p, [1.3, .25, 1.3], "#FFC428", compose(turn(1, phase*.6), turn(0, 1.45)), "tube")
        elif prop == "ball":
            camera.draw(p, [1.3]*3, "#FF6259", shape="ball")
        else:
            camera.draw(p, [1.1]*3, "#B684FF", compose(turn(1, phase*.45), turn(0, .26)))


def frames(block, shots, people):
    wide = any(s.get("pose") in ("shock", "jump", "point", "wave") for s in shots)
    camera = Camera(len(people) == 2, wide)
    camera.town()
    background, depth = camera.color.copy(), camera.depth.copy()
    count = int(block["source_seconds"]*FPS)
    for n in range(count):
        frame = block["start_frame"] + n/count*(block["end_frame"]-block["start_frame"])
        shot = next(s for s in shots if s["start_frame"] <= frame < s["end_frame"])
        u = (frame-shot["start_frame"])/(shot["end_frame"]-shot["start_frame"])
        camera.color[:] = background
        camera.depth[:] = depth
        for i, (idx, color) in enumerate(people):
            x = (i-.5)*(5.56 if wide else 4.62) if len(people) == 2 else 0
            pose = shot.get("pose", "idle") if i == 0 else "idle"
            prop = shot.get("prop", "none") if i == 0 else "none"
            actor(camera, idx, color, x, pose, prop, u, n/FPS)
        yield np.clip(camera.color, 0, 255).astype("uint8").tobytes()


def render_clips(episode: Path, plan: dict):
    """Create draft plates only. Do not replace existing clips."""
    clips = episode/"clips"
    clips.mkdir(exist_ok=True)
    if clips.is_symlink():
        raise ValueError("Choose a local clips directory")
    cast = {person["id"]: (i, person.get("color", COLORS[i % len(COLORS)]))
            for i, person in enumerate(plan["cast"])}
    if any(not re.fullmatch("#[0-9a-fA-F]{6}", c) for _, c in cast.values()):
        raise ValueError("Expected cast color like #FF784A")
    for shot in plan["shots"]:
        if shot.get("pose", "idle") not in POSES or shot.get("prop", "none") not in PROPS:
            raise ValueError(f"Unknown pose or prop in block {shot['block']}")
    for block in plan["blocks"]:
        key = block["id"]
        if not re.fullmatch("[0-9]+", key) or not 1 <= block["source_seconds"] <= 10:
            raise ValueError("Expected numeric block ID and 1..10 source seconds")
        if (clips/f"{key}.mp4").exists():
            raise FileExistsError(clips/f"{key}.mp4")
    with tempfile.TemporaryDirectory(dir=clips) as temp:
        for block in plan["blocks"]:
            key = block["id"]
            path = Path(temp)/f"{key}.mp4"
            people = [cast[k] for k in block["character_ids"][:2]]
            shots = [s for s in plan["shots"] if s["block"] == key]
            cmd = ["ffmpeg", "-v", "error", "-n", "-f", "rawvideo", "-pix_fmt", "rgb24",
                   "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "scale=270:480",
                   "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", str(path)]
            with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
                with proc.stdin:
                    for frame in frames(block, shots, people):
                        proc.stdin.write(frame)
                if proc.wait():
                    raise RuntimeError(f"FFmpeg failed for block {key}")
            print(f"Animatic {key} ready", flush=True)
        for path in Path(temp).glob("*.mp4"):
            with path.open("rb") as src, (clips/path.name).open("xb") as dst:
                shutil.copyfileobj(src, dst)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("episode", type=Path)
    episode = parser.parse_args().episode
    render_clips(episode, json.loads((episode/"plan.json").read_text(encoding="utf-8")))
