"""Shared cart, split checkout and restaurant ticket."""

from art import avatar, cover, sprig
from components import CREAM
from graphics import light, out, words
from ink import INK, LIME, WHITE, box, color, dot, label
from motion import ease
from optics import handset


def kitchen(c, t):
    light(c, t, 4)
    c.save()
    c.translate(0, -940 * ease(t, 866, 891) ** 2)
    words(c, t, 784, 126, 384, 111, "One ticket.", WHITE, "thin")
    words(c, t, 795, 125, 547, 159, "Order #042", WHITE)
    a = out(t, 812, 16)
    if a:
        box(c, 122, 605, 649 * a, 155, 79, LIME)
        words(c, t, 821, 184, 717, 111, "Extra basil", INK)
    c.restore()
    handset(c, t)


def finish(c, t):
    if t < 920:
        cover(c, "oven", 1.26 - 0.212 * ease(t, 900, 921))
        return
    cover(c, "basil", 1.015 + 0.087 * ease(t, 920, 990))
    words(c, t, 922, 105, 411, 129, "On just", WHITE, "thin")
    words(c, t, 931, 97, 596, 203, "one.", LIME, "title", 0, "roll")


def merge(c, t):
    c.clear(color(CREAM))
    z = out(t, 479, 24)
    u = ease(t, 520, 540)
    c.save()
    c.translate(960, 540 + 1050 * u * u)
    for i in range(2):
        x = (2 * i - 1) * (118 + 1100 * (1 - z))
        dot(c, x, -142, 153, CREAM)
        avatar(c, i, x, -142, 141)
    words(c, t, 492, 0, 292, 260, "One cart.", INK, "title", 0.5, "roll", 13)
    c.restore()


def cart(c, t):
    light(c, t, 2)
    c.save()
    c.translate(1010 * ease(t, 664, 687) ** 2, 0)
    for i, (name, note) in enumerate([("Mia", "Classic"), ("Sam", "Extra basil")]):
        start = 551 + i * 55
        y = 364 + i * 314
        a = out(t, start, 17)
        if a:
            avatar(c, i, 984, y, 89 * a)
            words(c, t, start, 1114, y - 20, 72, name, INK, "thin")
            words(c, t, start + (18 if i else 6), 1107, y + 102, 124, note, "BF260F" if i else INK)
    z = out(t, 639, 14)
    if z:
        sprig(c, 1723, 678, 122 * z, -32 + 62 * z)
    c.restore()
    handset(c, t)


def split(c, t):
    c.clear(color(LIME))
    v = ease(t, 704, 729)
    c.save()
    c.translate(0, -972 * ease(t, 766, 781) ** 2)
    words(c, t, 689, 960, 259, 133, "Split the bill.", INK, "title", 0.5, "roll", 11)
    if t < 715:
        q = ease(t, 703, 715)
        label(c, "€27", 960, 698 - 169 * q, 318 - 150 * q, INK, "title", 0.5, -17 + 9 * q, 1 - q)
    if v:
        for i, name in enumerate(["Mia", "Sam"]):
            x = 960 + (2 * i - 1) * 424 * v
            y = 576 + 254 * (1 - v)
            c.save()
            c.translate(x, y)
            c.scale(v, v)
            box(c, -390, -232, 780, 495, 81, INK if i == 0 else WHITE)
            fg = WHITE if i == 0 else INK
            avatar(c, i, -257, -113, 64)
            label(c, name, -158, -82, 84, fg, "title", 0, -4)
            label(c, "€13.50", 0, 111, 188, fg, "title", 0.5, -10)
            tick = out(t, 731 + 12 * i, 11)
            if tick:
                label(c, "Paid", 0, 214, 57, LIME if not i else "076F4E", "b", 0.5, -1, tick)
            c.restore()
    label(c, "Delivery included", 960, 952, 54, INK, "title", 0.5, -1.9, v)
    c.restore()
