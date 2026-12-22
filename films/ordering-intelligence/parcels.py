"""Delivery shot. Two cartons under a moving overhead lens."""

import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

from cartons import carton, material
from motion import ease

ROOT = Path.cwd()


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = "Delivery • two cartons"
    scene.frame_start, scene.frame_end = 1321, 1440
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 3
    scene.cycles.use_denoising = False
    scene.cycles.max_bounces = 0
    scene.cycles.use_adaptive_sampling = False
    scene.render.use_persistent_data = True
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 100
    scene.render.fps = 30
    scene.view_settings.view_transform = "Standard"
    scene.world = bpy.data.worlds.new("Soft fill")
    scene.world.color = (0.50, 0.48, 0.45)
    bpy.ops.mesh.primitive_plane_add(size=80)
    bpy.context.object.data.materials.append(material("Apricot", (0.93, 0.59, 0.35)))
    bpy.ops.object.light_add(type="SUN", location=(-4, 5, 9))
    key = bpy.context.object
    key.data.energy = 3.58
    key.data.angle = 0.004
    key.data.specular_factor = 0.15
    key.rotation_euler = (-key.location).to_track_quat("-Z", "Y").to_euler()
    left, right = carton(0), carton(1)
    bpy.ops.object.camera_add()
    cam = bpy.context.object
    scene.camera = cam
    cam.data.lens = 55
    for frame in range(1321, 1441):
        t = frame - 1321
        u = ease(t, 2, 82)
        cam.location = (-2.06 * (1 - u), -7.25 + 6.86 * u, 6.3 + 8.82 * u + 0.21 * ease(t, 78, 119))
        target = Vector((-2.06 * (1 - u), 0, 0.23))
        cam.rotation_euler = (target - cam.location).to_track_quat("-Z", "Y").to_euler()
        for i, o in enumerate((left, right)):
            v = 1 - (1 - ease(t, [-10, 23][i], [33, 71][i])) ** 2
            side = 2 * i - 1
            o.location = (side * (2.19 + 4.44 * (1 - v)), (0.12 - (1 - v) * 0.7) * side, 0)
            o.rotation_euler.z = math.radians(side * (-3 + 24 * (1 - v)))
        for o in [cam, left, right]:
            for prop in ("location", "rotation_euler"):
                o.keyframe_insert(prop, frame=frame)
    scene.frame_set(1410)
    bpy.ops.wm.save_as_mainfile(filepath=str(ROOT / "Origins-Packages.blend"), compress=True)


def render(indices):
    bpy.ops.wm.open_mainfile(filepath=str(ROOT / "Origins-Packages.blend"))
    s = bpy.context.scene
    s.render.image_settings.file_format = "JPEG"
    s.render.image_settings.quality = 96
    (ROOT / ".work/origins-boxes").mkdir(exist_ok=True)
    for frame in indices:
        s.frame_set(frame + 1)
        s.render.filepath = str(ROOT / f".work/origins-boxes/{frame}.jpg")
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    if sys.argv[1] == "build":
        build()
    if sys.argv[1] == "render":
        render([int(k) for k in sys.argv[2:]] or range(1320, 1440))
