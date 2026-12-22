"""One total parts into two receipts on the two payment notes."""

import skia as sk

from art import shade
from graphics import out, words
from ink import WHITE, color, label, line
from motion import ease
from people import GUESTS, portrait
from studio import CHERRY, OXIDE, PAPER


def receipt(c, t, i, u):
    direction = 2 * i - 1
    text, accent = (PAPER, WHITE) if i else (OXIDE, CHERRY)
    c.save()
    c.translate(960 + direction * (1440 - 960 * u), 0)
    c.clipRect(sk.Rect.MakeXYWH(-480, 0, 960, 1080))
    cols = ("A10D1F", "EB3622", "C8131B") if i else ("FFDAAE", "FFF5E6", "FFF9F2")
    shade(c, [(-430, 0), (406, 987)], list(map(color, cols)), [0, 0.47, 1])
    a = out(t, 856 + 3 * i, 20)
    c.translate(0, (1 - a) * 330 * direction)
    portrait(c, i, 0, 241, 107 * a)
    label(c, GUESTS[i][0], 0, 469, 98, text, "display_thin", 0.5, -4, a)
    # Each total comes to rest on the same baseline.
    c.save()
    c.clipRect(sk.Rect.MakeXYWH(-457, 519, 914, 232))
    label(c, "€13.50", 0, 712 + (1 - a) * 265, 244, accent, "display_title", 0.5, -10)
    c.restore()
    paid = out(t, 880 + 11 * i, 8)
    if paid:
        c.translate(0, 35 * (1 - paid))
        label(c, "Paid", 40, 895, 82, text, "display_title", 0.5, -3, paid)
        x = -134
        line(c, [(x, 864), (x + 18, 882), (x + 18 + 37 * paid, 882 - 46 * paid)], text, 8, paid)
    c.restore()


def split(c, t):
    spread = ease(t, 850, 871)
    gone = ease(t, 906, 919)
    if spread < 1:
        c.save()
        c.translate(960, 557)
        c.scale(1 + 0.37 * spread, 1 + 0.37 * spread)
        words(c, t, 839, 0, -195, 160, "Split the bill.", WHITE, "thin", 0.5, "spread", 9)
        words(c, t, 841, -10, 265, 547, "€27", WHITE, "title", 0.5, "rise", 9)
        c.restore()
    if spread:
        for i in (0, 1):
            c.save()
            c.translate(0, (2 * i - 1) * 1120 * gone**2)
            receipt(c, t, i, spread)
            c.restore()
