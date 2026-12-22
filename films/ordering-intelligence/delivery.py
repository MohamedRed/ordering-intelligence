"""Pickup and delivery diverge. Follow the call through to its destination."""

import skia as sk

from art import mark
from graphics import light, out, words
from ink import INK, LIME, WHITE, color, label
from motion import ease
from optics import handset
from people import pair


def dispatch(c, t):
    light(c, t, 3)
    if t < 1139:
        c.save()
        c.translate(1100 * ease(t, 1101, 1129) ** 2, 0)
        words(c, t, 1081, 905, 463, 118, "For Jo", WHITE, "thin")
        words(c, t, 1086, 899, 670, 197, "Pickup.", LIME)
        c.restore()
    else:
        c.save()
        c.translate(0, -900 * ease(t, 1184, 1200) ** 2)
        pair(c, 192, 238, 77 * out(t, 1140, 11))
        words(c, t, 1144, 111, 451, 102, "For Mia & Sam", WHITE, "thin")
        words(c, t, 1150, 104, 657, 181, "Delivery.", LIME)
        c.restore()
    handset(c, t)


def tracking(c, t):
    light(c, t, 3)
    c.save()
    c.translate(-1200 * ease(t, 1235, 1258) ** 2, 0)
    words(c, t, 1200, 141, 471, 146, "Track it", WHITE, "thin")
    words(c, t, 1207, 131, 690, 244, "live.", LIME)
    c.restore()
    if t > 1258:
        pair(c, 192, 214, 74 * out(t, 1258, 13))
        words(c, t, 1258, 120, 453, 156, "19:42", WHITE, "thin")
        words(c, t, 1270, 118, 657, 175, "Delivered.", LIME)
    handset(c, t)


def packages(c, t):
    c.drawImage(sk.Image.open(f".work/origins-boxes/{t}.jpg"), 0, 0)


def signoff(c, t):
    c.clear(color(LIME))
    u = out(t, 1440, 19)
    v = out(t, 1445, 16)
    width = label(None, "Ordering Intelligence", 0, 0, 141, INK, "title", 0, -141 * 0.046) + 141 * 0.078
    left = 960 - (width + 214) / 2
    mark(c, 960 + (left + 83 - 960) * v, 511, 167 + 991 * (1 - u) ** 2, INK)
    words(c, t, 1457, left + 214, 558, 141, "Ordering Intelligence", INK, "title", 0, "rise", 11)
    label(c, "liive.studio", 960, 706, 47, INK, "title", 0.5, -1.8, ease(t, 1462, 1474))
