"""Shared cart, split checkout and restaurant ticket."""

from graphics import out, words
from ink import WHITE, label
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
    words(c, t, 742, 906, 251, 111, "One shared cart.", OXIDE, "title", 0, "spread", 10)
    for i, (name, _, note) in enumerate(GUESTS):
        start = 746 + i * 29
        y = 463 + i * 260
        a = out(t, start, 17)
        if a:
            portrait(c, i, 984, y, 75 * a)
            words(c, t, start, 1106, y - 20, 68, name, OXIDE, "thin")
            words(c, t, start + (18 if i else 6), 1100, y + 90, 124, note, CHERRY if i else OXIDE)

    c.restore()
    handset(c, t)


def split(c, t):
    spread = ease(t, 851, 877)
    gone = ease(t, 910, 926)
    c.save()
    c.translate(0, -1100 * gone**2)
    words(c, t, 840, 960, 265, 143, "Split the bill.", WHITE, "title", 0.5, "spread", 11)
    if t < 862:
        a = ease(t, 852, 862)
        label(c, "€27", 960, 745 - 145 * a, 330 - 130 * a, WHITE, "display_title", 0.5, -10, 1 - a)
    if spread:
        for i, (name, _, _) in enumerate(GUESTS):
            d = 2 * i - 1
            x = 960 + d * 420 * spread
            c.save()
            c.translate(x, 536 + 140 * (1 - spread))
            c.scale(spread, spread)
            portrait(c, i, -94, -56, 57)
            label(c, name, -2, -27, 78, PAPER, "display_thin", 0, -2)
            label(c, "€13.50", 0, 184, 196, WHITE, "display_title", 0.5, -7)
            tick = out(t, 880 + 11 * i, 9)
            label(c, "Paid", 0, 293, 58, PAPER, "m", 0.5, -1, tick)
            c.restore()
    c.restore()
