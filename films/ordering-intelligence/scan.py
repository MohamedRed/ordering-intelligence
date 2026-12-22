"""Scan the animated printed restaurant menu and publish the same dishes."""

import skia as sk

from art import photo, shade
from components import BG, SUB, action, txt
from graphics import light, out, words
from ink import INK, LIME, WHITE, box, color, line
from motion import ease
from trattoria import DISHES


def headline(c, t):
    # The first word turns over while “menu.” travels into the scan shot.
    move = ease(t, 225, 253)
    x = 960 - 542 * move
    size = 1.46 - 0.46 * move
    c.save()
    c.translate(x - 1130 * ease(t, 285, 300) ** 2, 558)
    c.scale(size, size)
    c.clipRect(sk.Rect.MakeXYWH(-750, -262, 1500, 215))
    if t < 241:
        words(c, t, 193, 0, -92 - 216 * ease(t, 225, 241), 171, "One", WHITE, "title", 0.5, "roll", 10)
    words(c, t, 228, 0, -92 + 224 * (1 - ease(t, 228, 247)), 161, "Scan the", WHITE, "title", 0.5, span=9)
    c.restore()
    c.save()
    c.translate(x - 1130 * ease(t, 285, 300) ** 2, 558)
    c.scale(size, size)
    words(c, t, 201, 0, 147, 222, "menu.", LIME, "title", 0.5, "roll", 11)
    c.restore()


def menu_title(c, t):
    light(c, t + 195, 4)
    headline(c, t + 195)


def paper(c, t):
    light(c, t, 4)
    headline(c, t)
    c.save()
    c.translate(970 * (1 - ease(t, 239, 253)) ** 2, 0)
    card = sk.Image.open(f".work/menu/{t}.png")
    shadow = sk.ImageFilters.DropShadowOnly(16, 27, 28, 28, color("140501", 0.48))
    c.drawImage(card, 0, 0, sk.SamplingOptions(), sk.Paint(ImageFilter=shadow))
    c.drawImage(card, 0, 0)
    c.restore()
    opacity = ease(t, 251, 257) * (1 - ease(t, 284, 289))
    if not opacity:
        return
    c.save()
    c.translate(1400, 526)
    for x in [-1, 1]:
        for y in [-1, 1]:
            line(c, [(x * 303, y * 494), (x * 373, y * 494), (x * 373, y * 424)], WHITE, 6, opacity)
    scan = -465 + 928 * ease(t, 251, 288)
    glow = sk.GradientShader.MakeLinear(
        [(0, scan - 80), (0, scan + 18)],
        [color(LIME, 0), color(LIME, 0.59 * opacity), color(LIME, 0)],
        [0, 0.81, 1],
    )
    c.drawRect(sk.Rect.MakeXYWH(-369, scan - 80, 738, 98), sk.Paint(Shader=glow))
    box(c, -369, scan - 3, 738, 6, 3, LIME, opacity)
    c.restore()


def prices(c, t):
    from optics import handset

    light(c, t, 2)
    c.save()
    c.translate(1010 * ease(t, 366, 388) ** 2, 0)
    words(c, t, 307, 917, 445, 129, "Publish in", INK, "thin")
    words(c, t, 318, 912, 652, 183, "one tap.", "AB2310", "title", 0, "roll")
    c.restore()
    handset(c, t)


def menu(c, t):
    photo(c, "oven", 0, 0, 384, 223)
    shade(c, [(0, 93), (0, 222)], [color(BG, 0.08), color(BG), color(BG)], [0, 0.99, 1])
    txt(c, "Otto", 20, 205, 75)
    txt(c, "Vieux Nice", 354, 203, 23, WHITE, "title", 1)
    txt(c, "Pizzas au feu de bois", 24, 278, 31)
    for i, (name, cost, description) in enumerate(DISHES):
        v = out(t, 301 + 4 * i, 12)
        if v:
            c.save()
            c.translate(0, 36 * (1 - v))
            y = 353 + 96 * i
            txt(c, name, 24, y, 27)
            txt(c, f"€{cost}", 356, y, 25, LIME, "title", 1)
            txt(c, description, 25, y + 28, 16, SUB, "m")
            c.restore()
    action(c, "Published" if t >= 350 else "Publish menu", t >= 350)
