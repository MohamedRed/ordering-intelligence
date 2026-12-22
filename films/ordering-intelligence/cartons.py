"""Folded pizza cartons with two separate printed finishes."""

import math
from pathlib import Path

import bpy
import skia as sk

from branding import logo
from ink import INK, LIME, box, color, label
from people import GUESTS


def artwork(i, tag):
    s = sk.Surface(1000, 348) if tag else sk.Surface(1600, 1600)
    c = s.getCanvas()
    if tag:
        c.clear(color(LIME if i else INK))
        col = INK if i else "FFFFFF"
        guest, channel, preference = GUESTS[i]
        logo(c, channel, 159, 174, 232)
        label(c, guest, 324, 150, 144, col, "b", 0, -7)
        label(c, "#042", 947, 135, 78, col, "title", 1, -3)
        label(c, preference, 326, 283, 102, col, "title", 0, -4)
    else:
        paper, ink = ("ED3417", "FFF5E3") if not i else ("FFF2DA", "DE2F13")
        c.clear(color(paper))
        c.scale(1.6, 1.6)
        label(c, "Pizzeria", 54, 95, 54, ink, "title", 0, -2.5)
        label(c, "Nice", 944, 95, 54, ink, "title", 1, -2.5)
        c.save()
        c.rotate(-9, 500, 500)
        label(c, "Otto", 470, 605, 454, ink, "heavy", 0.5, -45)
        c.restore()
        for row in range(2):
            for j in range(row, 22, 2):
                box(c, 38 + 42 * j, 874 + 42 * row, 42, 42, 0, ink)
    file = Path(f".work/print{i}-{tag}.png").absolute()
    s.makeImageSnapshot().save(str(file), sk.kPNG)
    return file


def material(name, rgb=None, file=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    tree = m.node_tree
    shader = tree.nodes.get("Principled BSDF")
    shader.inputs["Roughness"].default_value = 0.83
    if file:
        node = tree.nodes.new("ShaderNodeTexImage")
        node.image = bpy.data.images.load(str(file))
        node.image.pack()
        node.location = (-470, 200)
        tree.links.new(node.outputs[0], shader.inputs["Base Color"])
    else:
        shader.inputs["Base Color"].default_value = (*rgb, 1)
    return m


def carton(i):
    bpy.ops.object.empty_add(type="PLAIN_AXES")
    root = bpy.context.object
    root.name = ("Mia", "Sam")[i]
    kraft = material("Kraft", (0.46, 0.25, 0.12))
    stock = material("Stock", [(0.845, 0.035, 0.01), (0.98, 0.89, 0.69)][i])
    dark = material("Vent", (0.025, 0.011, 0.004))

    def part(name, loc, mat):
        o = bpy.context.object
        o.name = name
        o.parent = root
        o.location = loc
        o.data.materials.append(mat)
        return o

    def panel(name, dims, loc, mat, bevel=0.012):
        bpy.ops.mesh.primitive_cube_add()
        o = part(name, loc, mat)
        o.dimensions = dims
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        b = o.modifiers.new("Board fold", "BEVEL")
        b.width = bevel
        b.segments = 3
        b.harden_normals = True

    panel("Folded base", (3.91, 3.91, 0.47), (0, 0, 0.237), stock, 0.026)
    panel("Board edge", (3.94, 3.94, 0.025), (0, 0, 0.048), kraft, 0.008)
    panel("Seam", (3.94, 3.94, 0.042), (0, 0, 0.404), kraft)
    panel("Lid", (4, 4, 0.1), (0, 0, 0.461), stock, 0.022)
    panel("Locking flap", (0.84, 0.028, 0.306), (0, -1.96, 0.29), stock)
    for side in [-1, 1]:
        for n in range(2):
            bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.068, depth=0.005)
            part("Vent", (side * (1.23 + n * 0.23), -1.956, 0.239), dark).rotation_euler.x = math.pi / 2
    for tag in (False, True):
        bpy.ops.mesh.primitive_plane_add(size=1)
        name = "Order slip" if tag else "Screen print"
        o = part(name, (0.678, -0.93, 0.515) if tag else (0, 0, 0.5116), material(name, file=artwork(i, tag)))
        o.scale = (2.04, 0.71, 1) if tag else (3.956, 3.956, 1)
        if tag:
            o.rotation_euler.z = math.radians(-6 if i else 4)
    return root
