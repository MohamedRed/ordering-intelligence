"""Shared cart, split checkout and restaurant ticket."""

from graphics import light, out, words
from ink import INK, LIME, WHITE, box, color, label
from motion import ease
from optics import handset
from people import GUESTS, portrait


def kitchen(c, t):
    light(c, t, 4)
    c.save()
    c.translate(0, -940 * ease(t, 1016, 1041) ** 2)
    portrait(c, 1, 194, 192, 69 * out(t, 931, 12))
    words(c, t, 939, 126, 384, 111, "Order #042", WHITE, "thin")
    words(c, t, 945, 125, 547, 151, "Sam’s pizza", WHITE)
    a = out(t, 948, 16)
    if a:
        box(c, 122, 605, 649 * a, 155, 79, LIME)
        words(c, t, 958, 184, 717, 111, "Extra basil", INK)
    c.restore()
    handset(c, t)


def cart(c, t):
    light(c, t, 2)
    c.save()
    c.translate(1010 * ease(t, 818, 840) ** 2, 0)
    words(c, t, 735, 894, 219, 105, "One shared cart.", INK, "title", 0, "spread", 10)
    for i, (name, _, note) in enumerate(GUESTS):
        start = 746 + i * 29
        y = 430 + i * 296
        a = out(t, start, 17)
        if a:
            portrait(c, i, 984, y, 89 * a)
            words(c, t, start, 1150, y - 20, 72, name, INK, "thin")
            words(c, t, start + (18 if i else 6), 1146, y + 102, 124, note, "BF260F" if i else INK)

    c.restore()
    handset(c, t)


def split(c, t):
    c.clear(color(LIME))
    v = ease(t, 854, 879)
    c.save()
    converge = ease(t, 914, 928)
    c.translate(0, -95 * converge)
    words(c, t, 839, 960, 259, 133, "Split the bill.", INK, "title", 0.5, "roll", 11)
    if t < 865:
        q = ease(t, 853, 865)
        label(c, "€27", 960, 698 - 169 * q, 318 - 150 * q, INK, "title", 0.5, -17 + 9 * q, 1 - q)
    if v:
        for i, (name, _, note) in enumerate(GUESTS):
            x = 960 + (2 * i - 1) * 424 * v * (1 - converge)
            y = 576 + 254 * (1 - v) + 140 * converge
            c.save()
            c.translate(x, y)
            size = v * (1 - 0.95 * converge)
            c.scale(size, size)
            box(c, -390, -232, 780, 495, 81, INK if i == 0 else WHITE)
            fg = WHITE if i == 0 else INK
            portrait(c, i, -257, -113, 64)
            label(c, name, -126, -82, 84, fg, "title", 0, -4)
            label(c, "€13.50", 0, 111, 188, fg, "title", 0.5, -10)
            tick = out(t, 881 + 12 * i, 11)
            if tick:
                label(c, "Paid", 0, 214, 57, LIME if not i else "076F4E", "b", 0.5, -1, tick)
            c.restore()
    label(c, "Delivery included", 960, 952, 54, INK, "title", 0.5, -1.9, v)
    c.restore()
