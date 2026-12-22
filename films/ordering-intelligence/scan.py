"""Scan the animated printed restaurant menu and publish the same dishes."""

import skia as sk

from art import photo, shade
from components import BG, SUB, action, txt
from graphics import out, words
from ink import LIME, WHITE, box, color, line
from motion import ease
from studio import CHERRY, OXIDE, PAPER
from trattoria import DISHES


def headline(c, t):
    # The first word turns over while “menu.” travels into the scan shot.
    move = ease(t, 224, 247)
    c.save()
    c.translate(117 - 1040 * ease(t, 284, 300) ** 2, 532)
    c.save()
    c.clipRect(sk.Rect.MakeXYWH(-40, -264, 910, 236))
    if t < 239:
        words(c, t, 193, 8, -93 - 194 * ease(t, 224, 239), 143, "One", PAPER, "thin", span=12)
    words(c, t, 225, 8, -93 + 194 * (1 - move), 129, "Scan the", PAPER, "thin", span=11)
    c.restore()
    words(c, t, 201, 0, 117, 278, "menu.", WHITE, "title", span=15)
    c.restore()


def paper(c, t):
    if t < 240:
        headline(c, t)
        return
    card = sk.Image.open(f".work/rosso-menu/{t}.png")
    shadow = sk.ImageFilters.DropShadowOnly(10, 24, 48, 48, color("400501", 0.27))
    c.drawImage(card, 0, 0, sk.SamplingOptions(), sk.Paint(ImageFilter=shadow))
    c.drawImage(card, 0, 0)
    headline(c, t)
    opacity = ease(t, 251, 257) * (1 - ease(t, 284, 289))
    if not opacity:
        return
    c.save()
    c.translate(1400, 526)
    for x in [-1, 1]:
        for y in [-1, 1]:
            line(c, [(x * 303, y * 494), (x * 373, y * 494), (x * 373, y * 424)], WHITE, 3, opacity)
    scan = -465 + 928 * ease(t, 251, 288)
    glow = sk.GradientShader.MakeLinear(
        [(0, scan - 80), (0, scan + 18)],
        [color(WHITE, 0), color(WHITE, 0.59 * opacity), color(WHITE, 0)],
        [0, 0.81, 1],
    )
    c.drawRect(sk.Rect.MakeXYWH(-369, scan - 80, 738, 98), sk.Paint(Shader=glow))
    box(c, -369, scan - 3, 738, 4, 2, WHITE, opacity)
    c.restore()


def prices(c, t):
    from optics import handset

    c.save()
    c.translate(1400 * ease(t, 350, 371) ** 2, 0)
    words(c, t, 307, 960, 479, 118, "Publish in", OXIDE, "thin")
    words(c, t, 314, 947, 643, 196, "one tap.", CHERRY, "title", 0, "roll")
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
