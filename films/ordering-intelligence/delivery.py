"""Pickup and delivery diverge. Follow the call through to its destination."""

import skia as sk

from art import mark
from graphics import out, words
from ink import label
from motion import ease
from optics import handset
from people import pair
from studio import CHERRY, OXIDE, PAPER
from type_motion import length


def dispatch(c, t):
    if t < 1139:
        c.save()
        c.translate(1100 * ease(t, 1108, 1136) ** 2, 0)
        words(c, t, 1088, 997, 493, 119, "For Jo", OXIDE, "thin")
        words(c, t, 1092, 986, 670, 207, "Pickup.", CHERRY)
        c.restore()
    else:
        c.save()
        c.translate(0, -900 * ease(t, 1184, 1200) ** 2)
        pair(c, 205, 312, 62 * out(t, 1140, 11))
        words(c, t, 1144, 133, 514, 110, "For Mia & Sam", OXIDE, "thin")
        words(c, t, 1150, 125, 677, 197, "Delivery.", CHERRY)
        c.restore()
    handset(c, t)


def tracking(c, t):
    c.save()
    c.translate(-1200 * ease(t, 1235, 1258) ** 2, 0)
    words(c, t, 1200, 149, 475, 145, "Track it", PAPER, "thin")
    words(c, t, 1207, 139, 696, 266, "live.", "FFAC79")
    c.restore()
    if t > 1258:
        pair(c, 197, 289, 62 * out(t, 1258, 13))
        words(c, t, 1258, 130, 504, 127, "19:42", PAPER, "thin")
        words(c, t, 1270, 124, 685, 179, "Delivered.", "FFAC79")
    handset(c, t)


def packages(c, t):
    c.drawImage(sk.Image.open(f".work/origins-boxes/{t}.jpg"), 0, 0)


def signoff(c, t):
    u = out(t, 1440, 19)
    v = out(t, 1445, 16)
    w = length("Ordering Intelligence", 115)
    left = 960 - (w + 169) / 2
    mark(c, 960 + (left + 67 - 960) * v, 511, 136 + 1100 * (1 - u) ** 2, CHERRY)
    words(c, t, 1457, left + 169, 553, 115, "Ordering Intelligence", OXIDE, "title", 0, "rise", 10)
    label(c, "liive.studio", 960, 696, 46, CHERRY, "display_title", 0.5, -1.2, ease(t, 1462, 1474))
