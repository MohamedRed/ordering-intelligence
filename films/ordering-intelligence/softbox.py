"""Moving strip lights reflected by the handset’s rounded metal and glass rim."""

import bpy
import numpy as np


def rig():
    recess = bpy.data.materials.new("Graphite • apertures")
    recess.use_nodes = True
    tree = recess.node_tree
    em = tree.nodes.new("ShaderNodeEmission")
    em.inputs[0].default_value = (0.04, 0.032, 0.036, 1)
    tree.links.new(em.outputs[0], tree.nodes.get("Material Output").inputs[0])
    for obj in bpy.context.scene.objects:
        if obj.name.startswith(("Speaker", "Pentalobe", "Contacts")):
            obj.material_slots[0].link = "OBJECT"
            obj.material_slots[0].material = recess
    w, h = 1024, 512
    lat, lon = np.mgrid[-np.pi / 2 : np.pi / 2 : h * 1j, -np.pi : np.pi : w * 1j]
    x, y, z = np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)
    rgb = np.zeros((h, w, 4), dtype=np.float32)
    rgb[:, :, 3] = 1
    # Slim edge light, large book light and warm return across from it.
    for direction, width, height, energy in [
        ((0.75, -0.18, 0.6), 0.11, 0.85, [0.96, 0.88, 0.74]),
        ((-0.8, 0.2, 0.5), 0.34, 0.83, [0.46, 0.55, 0.69]),
        ((0, 0.9, -0.22), 0.5, 0.14, [0.68, 0.27, 0.12]),
        ((0.17, -0.8, -0.5), 0.085, 0.65, [0.88, 0.85, 0.84]),
    ]:
        u, v, a = direction
        along = x * u + y * v + z * a
        cross = x * v - y * u
        falloff = np.exp(-((cross / width) ** 6 + ((z - a) / height) ** 6)) * np.clip(2 * along, 0, 1)
        rgb[:, :, :3] += falloff[:, :, None] * np.array(energy)
    panel = bpy.data.images.new("Riviera • travelling key", width=w, height=h, float_buffer=True)
    panel.pixels.foreach_set(rgb.ravel())
    panel.pack()
    for name, level in [("Titanium • satin", 0.73), ("Polished bevel", 0.48), ("Glass seal", 0.25)]:
        tree = bpy.data.materials[name].node_tree
        emit = next(n for n in tree.nodes if n.type == "EMISSION")
        coords = next(n for n in tree.nodes if n.type == "TEX_COORD")
        rot = tree.nodes.new("ShaderNodeVectorRotate")
        rot.location = (-850, -480)
        rot.rotation_type = "Z_AXIS"
        tex = tree.nodes.new("ShaderNodeTexEnvironment")
        tex.location = (-580, -480)
        tex.image = panel
        add = tree.nodes.new("ShaderNodeMixRGB")
        add.location = (-110, -290)
        add.blend_type = "ADD"
        tree.links.new(coords.outputs["Reflection"], rot.inputs["Vector"])
        tree.links.new(rot.outputs[0], tex.inputs[0])
        tree.links.new(emit.inputs[0].links[0].from_socket, add.inputs[1])
        tree.links.new(tex.outputs[0], add.inputs[2])
        tree.links.new(add.outputs[0], emit.inputs[0])
        for t, val in (
            (0, 0),
            (14, 0),
            (15, level),
            (84, level),
            (98, 0),
            (389, 0),
            (394, level),
            (467, level * 0.72),
            (486, level * 0.43),
            (510, level * 0.7),
            (546, level),
            (660, level * 0.74),
            (735, level * 0.76),
            (839, level),
            (873, level * 0.78),
            (922, level),
            (930, level),
            (1034, level),
            (1049, 0),
            (1167, 0),
            (1190, level),
            (1319, level),
            (1360, level * 0.8),
            (1403, level),
        ):
            add.inputs[0].default_value = val * (0.33 if t <= 84 else 1)
            add.inputs[0].keyframe_insert("default_value", frame=t + 1)
        if name == "Titanium • satin":
            for t, v in ((15, 0.62), (36, 0.68), (59, 1)):
                emit.inputs[1].default_value = v
                emit.inputs[1].keyframe_insert("default_value", frame=t + 1)
        for t, angle in (
            (15, -0.9),
            (45, 0.9),
            (97, 2.4),
            (390, -1.9),
            (439, 1.0),
            (475, 2.6),
            (496, 0.8),
            (534, -1.6),
            (575, 0.28),
            (615, 2.55),
            (680, -0.26),
            (763, 2.26),
            (839, -1.7),
            (869, 1.73),
            (907, -1),
            (930, -2.4),
            (974, 0.48),
            (1049, 2.08),
            (1167, -0.2),
            (1319, 3.15),
            (1354, 0.4),
            (1381, 2.05),
            (1403, -1.6),
        ):
            rot.inputs["Angle"].default_value = angle
            rot.inputs["Angle"].keyframe_insert("default_value", frame=t + 1)
