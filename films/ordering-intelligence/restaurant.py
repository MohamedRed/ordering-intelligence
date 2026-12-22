"""Shared cart and restaurant ticket."""

from graphics import out, words
from ink import WHITE
from motion import ease
from optics import handset
from people import GUESTS, portrait
from studio import CHERRY, OXIDE, PAPER


def kitchen(c, t):
    c.save()
    c.translate(-1150 * ease(t, 993, 1011) ** 2, 0)
    portrait(c, 1, 192, 354, 66 * out(t, 943, 13))
    words(c, t, 943, 288, 387, 86, "Order #042", PAPER, "thin")
    words(c, t, 949, 120, 559, 135, "Sam’s pizza", WHITE)
    words(c, t, 958, 125, 710, 143, "Extra basil", PAPER, "thin")
    c.restore()
    handset(c, t)


def cart(c, t):
    c.save()
    c.translate(1010 * ease(t, 818, 840) ** 2, 0)
    words(
        c,
        t,
        751,
        918 + 170 * (1 - ease(t, 750, 760)),
        278,
        124,
        "One shared cart.",
        OXIDE,
        "title",
        0,
        "spread",
        10,
    )
    for i, (name, _, note) in enumerate(GUESTS):
        start = 754 + i * 21
        y = 463 + i * 260
        a = out(t, start, 17)
        if a:
            portrait(c, i, 984, y, 75 * a)
            words(c, t, start, 1106, y - 20, 68, name, OXIDE, "thin")
            words(c, t, start + (18 if i else 6), 1100, y + 90, 124, note, CHERRY if i else OXIDE)

    c.restore()
    handset(c, t)
