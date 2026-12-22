"""Re-key the isolated machined handset. All graphics and light maps packed."""

import sys
from pathlib import Path

import bpy
import numpy as np

from ink import END, FPS, H, W
from motion import frames, project, shots
from softbox import rig as light_rig

root = Path.cwd()
base = root / "assets/Handset.blend"
out = root / "Riviera.blend"


def interface(pack):
    m = bpy.data.materials.new("Otto • OLED")
    m.use_nodes = True
    tree = m.node_tree
    tree.nodes.clear()
    em = tree.nodes.new("ShaderNodeEmission")
    em.inputs[0].default_value = (0.013, 0.017, 0.02, 1)
    target = tree.nodes.new("ShaderNodeOutputMaterial")
    target.location = (230, 0)
    tree.links.new(em.outputs[0], target.inputs[0])
    if pack:
        prev = None
        for i, (start, end, name, _) in enumerate(shots):
            tex = tree.nodes.new("ShaderNodeTexImage")
            tex.location = (-1490, -i * 360)
            tex.image = bpy.data.images.load(str(root / f"assets/app/{name}.png"))
            tex.image.colorspace_settings.name = "Non-Color"
            tex.image.pack()
            if prev is None:
                prev = tex.outputs["Color"]
                continue
            mix = tree.nodes.new("ShaderNodeMixRGB")
            mix.location = (-1300 + 270 * i, -i * 245)
            tree.links.new(prev, mix.inputs[1])
            tree.links.new(tex.outputs["Color"], mix.inputs[2])
            for f, v in [(start, 0), (start + 1, 1)]:
                mix.inputs[0].default_value = v
                mix.inputs[0].keyframe_insert("default_value", frame=f)
            prev = mix.outputs[0]
        tree.links.new(prev, em.inputs[0])
    bpy.data.objects["Retina • animated interface"].data.materials.append(m)


def build(pack=True):
    bpy.ops.wm.open_mainfile(filepath=str(base))
    scene = bpy.context.scene
    scene.name = "Riviera • devices"
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 4
    scene.cycles.max_bounces = 0
    scene.cycles.use_denoising = False
    scene.cycles.use_adaptive_sampling = False
    scene.render.use_persistent_data = True
    scene.render.resolution_x = W
    scene.render.resolution_y = H
    scene.render.resolution_percentage = 100
    scene.render.fps = FPS
    scene.render.film_transparent = True
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.image_settings.compression = 35
    scene.view_settings.view_transform = "Raw"
    scene.render.dither_intensity = 0
    scene.frame_end = END
    cam = bpy.data.objects.new("Shift lens", bpy.data.cameras.new("Portrait"))
    scene.collection.objects.link(cam)
    scene.camera = cam
    cam.location = (0, 0, 26.5)
    rig = bpy.data.objects["Phone • optical centre"]
    rig.rotation_mode = "XYZ"
    rig.scale = (1, 1, 1)
    light_rig()
    interface(pack)
    for t, (_, x, y, h, *angles) in frames.items():
        cam.data.lens = 36 * 2650 * h / (W * 850)
        cam.data.shift_x = (W / 2 - x) / W
        cam.data.shift_y = (y - H / 2) / W
        for name in ["lens", "shift_x", "shift_y"]:
            cam.data.keyframe_insert(name, frame=t + 1)
        rig.rotation_euler = np.deg2rad(angles)
        rig.keyframe_insert("rotation_euler", frame=t + 1)
    for t in range(END):
        if (t in frames) != (t - 1 in frames) or t == 0:
            if t > 0:
                rig.location = (0, 0, 0 if t - 1 in frames else 40)
                rig.keyframe_insert("location", frame=t)
            rig.location = (0, 0, 0 if t in frames else 40)
            rig.keyframe_insert("location", frame=t + 1)
    for start, end, name, _ in shots:
        scene.timeline_markers.new(name, frame=start + 1)
    scene.frame_set(157)
    scene.render.filepath = "//.work/rim-"
    if pack:
        bpy.ops.wm.save_as_mainfile(filepath=str(out), compress=True)


def render(indices):
    load_saved()
    render_frames(indices)


def load_saved():
    bpy.ops.wm.open_mainfile(filepath=str(out))
    # Retain the geometry and studio edits. Dynamic glass is composited at 4x.
    bpy.data.objects["Retina • animated interface"].data.materials.clear()
    interface(False)


def render_frames(indices):
    scene = bpy.context.scene
    scene.render.use_border = True
    for t in indices:
        dest = root / f".work/Riviera/{t:04}.png"
        dest.parent.mkdir(parents=True, exist_ok=True)
        scene.frame_set(t + 1)
        # The glass outline excludes the underside, speakers and charging port.
        # At grazing angles the full camera gate must include those faces.
        scene.render.use_border = abs(frames[t][4]) < 40 and frames[t][3] < 1550
        quad = project(t, 425, 880) / [W, H]
        low, high = quad.min(0) - 0.08, quad.max(0) + 0.08
        scene.render.border_min_x = max(0, low[0])
        scene.render.border_max_x = min(1, high[0])
        scene.render.border_min_y = max(0, 1 - high[1])
        scene.render.border_max_y = min(1, 1 - low[1])
        scene.render.filepath = str(dest)
        bpy.ops.render.render(write_still=True)
        print(t, flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "build":
        build()
    elif sys.argv[1] == "render":
        render([int(i) for i in sys.argv[2:]] or frames)
