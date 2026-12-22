"""The paper card and digital menu use the same prices and ingredients."""

from pathlib import Path

import numpy as np
import skia as sk

from ink import box, color, label, paint, pixels

RED, DARK = "AC1E0E", "3D221A"
DISHES = (
    ("Margherita", 12, "San Marzano, fior di latte, basilic"),
    ("Marinara", 10, "Tomate, ail frais, origan, huile d’olive"),
    ("Diavola", 15, "Salame piccante, mozzarella, piment"),
    ("Al pesto", 14, "Pesto de basilic, ricotta, pignons"),
)


def stock():
    # Stable fibre and tooth on both faces of the card.
    s = sk.Surface(1800, 2520)
    c = s.getCanvas()
    c.scale(3, 3)
    c.clear(color("FFF2D9"))
    label(c, "Pizzeria", 40, 60, 28, RED, "m", 0, -1)
    label(c, "Vieux Nice", 560, 60, 28, RED, "m", 1, -1)
    c.save()
    c.rotate(-8, 300, 163)
    label(c, "Otto", 290, 228, 205, RED, "heavy", 0.5, -20.5)
    c.restore()
    label(c, "Pizzas au feu de bois", 300, 313, 30, RED, "m", 0.5, -0.7)
    face = sk.Typeface.MakeFromFile("assets/app/DMSerifDisplay-Regular.ttf")
    for i, (name, price, detail) in enumerate(DISHES):
        y = 401 + 96 * i
        c.drawString(name, 40, y, sk.Font(face, 43), paint(DARK))
        label(c, f"{price} €", 559, y, 36, DARK, "m", 1, -1)
        label(c, detail, 41, y + 34, 23, DARK, "r", 0, -0.36)
    label(c, "Sur place ou à emporter", 40, 779, 22, RED, "m", 0, -0.4)
    label(c, "18h – 23h", 560, 779, 22, RED, "m", 1, -0.4)
    for j in range(2):
        for i in range(j, 30, 2):
            box(c, 20 * i, 800 + 20 * j, 20, 20, 0, RED)
    rgb = pixels(s)[:, :, :3]
    rng = np.random.default_rng(173)
    grain = rng.normal(0, 6, (2520, 1800)).astype(np.float32)
    for scale in [6, 30]:
        grain += rng.normal(0, 1.65, (2520 // scale, 1800 // scale)).repeat(scale, 0).repeat(scale, 1)
    data = np.uint8(np.clip(rgb.astype(np.float32) + grain[:, :, None], 0, 255))
    file = Path(".work/otto-print.png").resolve()
    rgba = np.empty((2520, 1800, 4), np.uint8)
    rgba[:, :, :3] = data[:, :, ::-1]
    rgba[:, :, 3] = 255
    sk.Image.fromarray(rgba, colorType=sk.ColorType.kRGBA_8888_ColorType).save(str(file), sk.kPNG)
    return file
