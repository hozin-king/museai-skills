"""Export an isolated, editable animation using the Blender Python runtime."""
import argparse
import json
from math import pi, sin
from pathlib import Path
import sys

import bmesh
import bpy
from mathutils import Vector


def linear(code):
    return tuple((int(code[j:j+2], 16) / 255) ** 2.2 for j in (1, 3, 5)) + (1,)


def socket(node, name):
    return next(s for s in node.inputs if s.identifier == name)


def choice(obj, prop, value):
    allowed = [i.identifier for i in obj.bl_rna.properties[prop].enum_items]
    if value not in allowed:
        raise ValueError(f"{value} missing in {prop}. Supported values {allowed}")
    setattr(obj, prop, value)


class Stage:
    def __init__(self, plan):
        self.ids, self.colors, self.meshes = [], {}, {}
        self.plan = plan

    def own(self, data):
        self.ids.append(data)
        return data

    def obj(self, name, data, loc, parent=None):
        ob = self.own(bpy.data.objects.new(name, data))
        self.scene.collection.objects.link(ob)
        ob.parent, ob.location = parent, loc
        return ob

    def color(self, code):
        if code not in self.colors:
            m = self.own(bpy.data.materials.new("Town " + code))
            m.diffuse_color = linear(code)
            if not m.use_nodes:
                m.use_nodes = True
            bsdf = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
            socket(bsdf, "Base Color").default_value = linear(code)
            socket(bsdf, "Roughness").default_value = .48
            self.colors[code] = m
        return self.colors[code]

    def part(self, name, loc, size, code, parent=None, shape="box"):
        key = size, code, shape
        if key not in self.meshes:
            data = self.own(bpy.data.meshes.new(name))
            bm = bmesh.new()
            if shape == "box":
                bmesh.ops.create_cube(bm, size=1)
            elif shape == "ball":
                bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=16, radius=.5)
            else:
                bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=40,
                                      radius1=.5, radius2=.5, depth=1)
            for v in bm.verts:
                v.co = Vector([a*b for a, b in zip(v.co, size)])
            if shape != "ball":
                bmesh.ops.bevel(bm, geom=list(bm.edges), offset=min(.046, min(size)*.12),
                                segments=3, profile=.5)
            bm.to_mesh(data)
            bm.free()
            data.materials.append(self.color(code))
            self.meshes[key] = data
        return self.obj(name, self.meshes[key], loc, parent)

    def setup(self):
        scene = self.scene = self.own(bpy.data.scenes.new("Town · " + self.plan["title"][:36]))
        scene.frame_start, scene.frame_end = 1, self.plan["duration_frames"]
        r = scene.render
        r.fps, r.fps_base = self.plan["fps"], 1.0
        r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, 100
        choice(r.image_settings, "file_format", "PNG")
        try:
            r.engine = "CYCLES"
        except TypeError as exc:
            raise RuntimeError("Enable Cycles in Blender") from exc
        choice(scene.cycles, "device", "CPU")
        scene.cycles.samples = 12
        scene.cycles.use_denoising = True
        scene.world = self.own(bpy.data.worlds.new("Soft daylight"))
        if not scene.world.use_nodes:
            scene.world.use_nodes = True
        sky = next(n for n in scene.world.node_tree.nodes if n.type == "BACKGROUND")
        socket(sky, "Color").default_value = (.63, .78, 1, 1)
        socket(sky, "Strength").default_value = .8
        cam = self.own(bpy.data.cameras.new("Town portrait"))
        choice(cam, "type", "ORTHO")
        scene.camera = self.obj("Portrait camera", cam, (3, -27, 8))
        scene.camera.rotation_euler = (Vector((0, 0, 3.2)) - scene.camera.location).to_track_quat("-Z", "Y").to_euler()
        light = self.own(bpy.data.lights.new("Softbox", "AREA"))
        light.energy, light.size = 1900, 7
        lamp = self.obj("Softbox", light, (-5, -7, 11))
        lamp.rotation_euler = (Vector((0, 0, 2)) - lamp.location).to_track_quat("-Z", "Y").to_euler()
        box = self.part
        box("Sky", (0, 17, 8), (62, .3, 34), "#5ECDFF")
        box("Square", (0, 0, -.2), (65, 45, .4), "#F0DFBF")
        box("Lane", (0, -3, .01), (42, 1.9, .02), "#89ACC0")
        for i in range(-5, 6):
            box("Lane stripe", (2*i, -3, .03), (1, .12, .02), "#FFF8D3")
            box("Paving", (i*2, 3, .04), (1.96, .5, .22), "#FBF4E5")
        for i in range(-2, 3):
            x, h = i*5.4, (6, 5, 4, 7, 5)[i+2]
            hue = ("#838FFC", "#F7AE52", "#FF827D", "#66CBC5", "#B8A4E8")[i+2]
            box("House", (x, 9, h/2), (5, 4, h), hue)
            box("Cornice", (x, 9, h+.12), (5.3, 4.3, .28), "#FFF2DC")
            for dx in (-1.25, 0, 1.25):
                box("Window", (x+dx, 6.98, h-1.1), (.83, .16, 1.23), "#3B648A")
                box("Sill", (x+dx, 6.89, h-1.76), (1, .29, .14), "#FFF6DB")
            for n in range(9):
                box("Awning", (x+(n-4)*.5, 6.64, 2), (.5, .88, .33),
                    "#FFFBE3" if n%2 else hue)
        for x in (-5.6, -2.85, 2.88, 5.6):
            box("Trunk", (x, 4.6, 1.18), (.34, .38, 2.36), "#935749")
            box("Canopy", (x, 4.6, 2.66), (1.77, 1.65, 2.17), "#34AE7C")
            box("Canopy", (x+.14, 4.6, 3.67), (1.3, 1.33, .87), "#77D26A")

    def actor(self, c, index):
        root = self.obj(c["id"], None, (0, 0, 0))
        shirt = c.get("color", ("#21BAC6", "#F68051", "#8E61E8")[index%3])
        skin = ("#FFBD7F", "#AE6A41", "#DE935A")[index%3]
        box = self.part
        box("Shirt", (0, 0, 3), (2, 1.05, 2), shirt, root)
        box("Badge", (-.48, -.54, 3.42), (.48, .06, .23), "#FFE176", root)
        head = self.obj("Neck", None, (0, 0, 4), root)
        box("Head", (0, 0, .55), (1.52, 1.52, 1.12), skin, head, "tube")
        hair = ("#322440", "#69332A", "#272437")[index%3]
        box("Hair", (0, 0, 1.11), (1.69, 1.68, .47), hair, head, "tube")
        box("Fringe", (-.36, -.67, .94), (.71, .31, .31), hair, head).rotation_euler.y = -.18
        for x in (-.29, .29):
            box("Eye", (x, -.695, .61), (.105, .085, .185), "#201727", head, "ball")
        for i in range(-5, 6):
            box("Smile", (i*.049, -.755+.0016*i*i, .291+.004*i*i),
                (.075, .047, .057), "#2B1928", head, "ball")
        joints = []
        for sign in (-1, 1):
            arm = self.obj("Shoulder", None, (sign*1.51, 0, 3.65), root)
            leg = self.obj("Hip", None, (sign*.51, 0, 2), root)
            joints.append((sign, arm, leg))
            box("Sleeve", (0, 0, -.42), (.98, 1, 1.54), shirt, arm)
            box("Hand", (0, 0, -1.42), (.98, 1, .46), skin, arm)
            box("Leg", (0, 0, -.91), (.98, 1, 1.82), "#304269", leg)
            box("Sole", (0, -.02, -1.91), (.98, 1.04, .18), "#FC5E50", leg)
        return root, head, joints

    @staticmethod
    def key(obj, attr, value, frame):
        setattr(obj, attr, value)
        obj.keyframe_insert(data_path=attr, frame=frame)

    def animate(self):
        key, scene = self.key, self.scene
        actors = {c["id"]: self.actor(c, i) for i, c in enumerate(self.plan["cast"])}
        props = {p: self.part(p, (0, 0, 0), size, color, shape=shape)
                 for p, size, color, shape in [("coin", (1.18, 1.18, .17), "#FFBC15", "tube"),
                                               ("ball", (1, 1, 1), "#FF655A", "ball"),
                                               ("box", (1, 1, 1), "#B57DF8", "box")]}
        blocks = {b["id"]: b for b in self.plan["blocks"]}
        for shot in self.plan["shots"]:
            start, end = shot["start_frame"] + 1, shot["end_frame"]
            ids = blocks[shot["block"]]["character_ids"][:2]
            two = len(ids) == 2
            pose, prop = shot.get("pose", "idle"), shot.get("prop", "none")
            scene.timeline_markers.new(shot["block"] + " " + shot["action"][:44], frame=start)
            for f in sorted(set([start, end] + list(range(start+3, end, 3)))):
                u = (f-start) / max(1, end-start)
                wave, pulse = sin(2*pi*u), 4*u*(1-u)
                key(scene.camera.data, "ortho_scale", 20.6 if two else 12.2, f)
                for name, (root, head, joints) in actors.items():
                    x = (-2.75 if ids and name == ids[0] else 2.75) if two else 0
                    action = pose if ids and name == ids[0] else "idle"
                    z = 1.4*pulse if action == "jump" else 0
                    step = .52*wave if action == "walk" else 0
                    if action == "walk":
                        x += .88*(u-.5)
                        z += .12*wave**2
                    key(root, "location", (x, 0, z), f)
                    key(root, "scale", (1,)*3 if name in ids else (0,)*3, f)
                    key(head, "rotation_euler", (-.25*pulse if action == "shock" else .05*wave,
                                                 .1*wave, .27*pulse if action == "point" else 0), f)
                    for sign, arm, leg in joints:
                        opening = .06
                        if action in ("jump", "shock"):
                            opening += pulse*(1.75 if action == "jump" else 2.38)
                        if sign == 1 and action in ("wave", "point"):
                            opening += (2.26+.32*sin(4*pi*u) if action == "wave" else 1.56)*min(1, u*5)
                        key(arm, "rotation_euler", (-step*sign, -opening*sign, 0), f)
                        key(leg, "rotation_euler", (step*sign, 0, 0), f)
                for name, obj in props.items():
                    key(obj, "scale", (1,)*3 if name == prop else (0,)*3, f)
                    key(obj, "location", (-2.75 if two else 0, 0, 6.5+1.4*pulse), f)
                    key(obj, "rotation_euler", (1.34, .22, 2*pi*u), f)
        scene.frame_set(1)
        for obj in [*scene.objects, scene.camera.data]:
            if obj.animation_data and obj.animation_data.action:
                self.own(obj.animation_data.action)


def export(episode, output, still=None, frame=1):
    """Export just this scene and its dependencies. Preserve the current scene."""
    output = Path(output).resolve()
    if output.suffix != ".blend" or output.exists():
        raise ValueError("Choose a fresh .blend path")
    if still and (Path(still).exists() or Path(still).suffix != ".png"):
        raise ValueError("Choose a fresh .png path")
    plan = json.loads((Path(episode)/"plan.json").read_text(encoding="utf-8"))
    stage = Stage(plan)
    try:
        stage.setup()
        stage.animate()
        scene = stage.scene
        bpy.data.libraries.write(str(output), {scene}, fake_user=True, compress=True)
        print(f"Saved {output.name}, {len(scene.objects)} objects, {scene.frame_end} frames")
        if still:
            scene.render.resolution_percentage = 25
            scene.render.filepath = str(Path(still).resolve())
            with bpy.context.temp_override(scene=scene, view_layer=scene.view_layers[0]):
                scene.frame_set(min(max(frame, 1), scene.frame_end))
                bpy.context.evaluated_depsgraph_get()
                bpy.ops.render.render(scene=scene.name, write_still=True)
    finally:
        if stage.ids:
            bpy.data.batch_remove(ids=stage.ids)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("episode", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--still", type=Path)
    parser.add_argument("--frame", type=int, default=1)
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:])
    export(args.episode, args.out, args.still, args.frame)
