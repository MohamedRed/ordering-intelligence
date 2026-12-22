"""Capture a printed menu and publish the three parsed items."""

from art import photo, shade
from components import BG, CREAM, action, txt
from graphics import light, out, words
from ink import INK, LIME, WHITE, box, color, label, line
from motion import ease

ITEMS = [("Margherita", "€12"), ("Classica", "€10"), ("Basil pesto", "€14")]


def paper(c, t):
    light(c, t, 4)
    c.save()
    c.translate(-1130 * ease(t, 285, 300) ** 2, 0)
    words(c, t, 240, 127, 466, 171, "Scan the", WHITE, span=10)
    words(c, t, 245, 120, 705, 222, "menu.", LIME, "title", 0, "roll", 11)
    c.restore()
    c.save()
    q = ease(t, 289, 300)
    c.translate(1390 - 525 * q, 540 + 100 * q)
    c.scale(1 - 0.23 * q, 1 + 0.23 * q)
    box(c, -333, -411, 666, 822, 11, CREAM)
    label(c, "Otto", 0, -166, 207, "A82715", "title", 0.5, -17)
    label(c, "Pizzeria   /   Nice", 0, -92, 41, INK, "m", 0.5, -1)
    scan = -393 + 785 * ease(t, 242, 291)
    for i, (dish, price) in enumerate(ITEMS):
        y = 39 + 115 * i
        a = out(t, 266 + i * 5, 7)
        box(c, -304, y - 66, 608 * a, 90, 12, LIME, a)
        label(c, dish, -272, y, 54, INK, "title", 0, -2)
        label(c, price, 272, y, 54, INK, "title", 1, -2)
    for x in [-1, 1]:
        for y in [-1, 1]:
            line(c, [(x * 296, y * 443), (x * 366, y * 443), (x * 366, y * 373)], WHITE, 8, 1 - q)
    for j in range(1, 8):
        box(c, -357, scan - 6 * j, 714, j * 12, 4, LIME, 0.051 * (1 - q))
    box(c, -362, scan - 4, 724, 8, 4, LIME, 1 - q)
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
    photo(c, "oven", 0, 0, 384, 256)
    shade(c, [(0, 112), (0, 255)], [color(BG, 0.08), color(BG), color(BG)], [0, 0.99, 1])
    txt(c, "Otto", 20, 241, 75)
    txt(c, "Nice", 354, 239, 24, WHITE, "title", 1)
    txt(c, "Tonight’s menu", 24, 314, 34)
    for i, (name, cost) in enumerate(ITEMS):
        y = 385 + 112 * i
        photo(c, ["oven", "pizza", "basil"][i], 25, y - 39, 81, 81, 0.5, 18)
        txt(c, name, 121, y - 1, 23)
        txt(c, "Available", 121, y + 25, 15, LIME, "m")
        txt(c, cost, 354, y + 6, 21, WHITE, "title", 1)
    action(c, "Published" if t >= 350 else "Publish menu", t >= 350)
