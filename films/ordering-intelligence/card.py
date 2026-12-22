"""A curved paper menu with printed texture, animated on a studio stage."""

import sys
from math import radians, sin
from pathlib import Path

import bpy

from cartons import material
from motion import ease
from trattoria import stock

ROOT = Path.cwd()
FILE = ROOT / "Rosso-Menu.blend"


def paper():
    # Dense enough for curled corners, with UVs on the unbent stock.
    n, m = 64, 80
    uv = [(i / n, j / m) for j in range(m + 1) for i in range(n + 1)]

    def bend(u, v):
        x, y = u * 2 - 1, v * 2 - 1
        h = 0.075 * x * x + 0.12 * (1 - u) ** 6 * v**3 + 0.19 * u**5 * (1 - v) ** 3 + 0.036 * sin(5 * x + 2 * y)
        return (x * 1.5, y * 2.1, h)

    faces = []
    for j in range(m):
        for i in range(n):
            k = j * (n + 1) + i
            faces.append((k, k + 1, k + n + 2, k + n + 1))
    mesh = bpy.data.meshes.new("Card stock")
    mesh.from_pydata([bend(*p) for p in uv], [], faces)
    layer = mesh.uv_layers.new()
    for loop in mesh.loops:
        layer.data[loop.index].uv = uv[loop.vertex_index]
    for face in mesh.polygons:
        face.use_smooth = True
    o = bpy.data.objects.new("Otto • menu", mesh)
    bpy.context.collection.objects.link(o)
    o.data.materials.append(material("Letterpress", file=stock()))
    o.modifiers.new("Thickness", "SOLIDIFY").thickness = 0.009
    return o


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.name = "Otto • menu scan"
    s.frame_start, s.frame_end = 196, 300
    s.render.engine = "CYCLES"
    s.cycles.samples = 4
    s.cycles.max_bounces = 0
    s.cycles.use_denoising = False
    s.cycles.use_adaptive_sampling = False
    s.render.use_persistent_data = True
    s.render.resolution_x, s.render.resolution_y = 1920, 1080
    s.render.resolution_percentage = 100
    s.render.fps = 30
    s.render.film_transparent = True
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.color_mode = "RGBA"
    s.render.image_settings.compression = 12
    s.view_settings.view_transform = "Standard"
    s.world = bpy.data.worlds.new("Ambient")
    s.world.color = (0.50, 0.45, 0.4)
    card = paper()
    bpy.ops.object.light_add(type="SUN", location=(-4, 5, 8))
    key = bpy.context.object
    key.data.energy = 3.3
    key.data.angle = 0.015
    key.rotation_euler = (-key.location).to_track_quat("-Z", "Y").to_euler()
    bpy.ops.object.camera_add(location=(0, 0, 13))
    s.camera = bpy.context.object
    s.camera.data.lens = 53
    # Start inches above the ink, then pull back to the scan distance.
    for t in range(195, 300):
        enter = ease(t, 195, 256)
        turn = ease(t, 246, 293)
        leave = ease(t, 288, 300)
        close = (1 - enter) ** 2
        card.location = (
            2.02 - 0.75 * close - 2.45 * leave,
            0.07 - 1.08 * close - 0.5 * leave,
            8.65 * close + 3.5 * leave,
        )
        card.rotation_euler = tuple(
            map(
                radians,
                (
                    6 - 10 * turn - 32 * close,
                    -29 * (1 - enter) + 9 - 15 * turn,
                    -11 * (1 - enter) - 4 + 8 * turn - 4 * leave,
                ),
            )
        )
        for prop in ("location", "rotation_euler"):
            card.keyframe_insert(prop, frame=t + 1)
    s.frame_set(270)
    bpy.ops.wm.save_as_mainfile(filepath=str(FILE), compress=True)


def render(indices):
    (ROOT / ".work/rosso-menu").mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.open_mainfile(filepath=str(FILE))
    s = bpy.context.scene
    for t in indices:
        s.frame_set(t + 1)
        s.render.filepath = str(ROOT / f".work/rosso-menu/{t}.png")
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    if sys.argv[1] == "build":
        build()
    elif sys.argv[1] == "render":
        render([int(i) for i in sys.argv[2:]] or range(195, 300))
