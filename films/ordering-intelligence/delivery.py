"""Pickup and delivery diverge. Follow the call through to its destination."""

from art import cover, disc, mark, sprig
from components import CREAM
from graphics import centred, light, out, words
from ink import INK, LIME, WHITE, color, label
from motion import ease
from optics import handset


def dispatch(c, t):
    light(c, t, 3)
    if t < 1079:
        c.save()
        c.translate(1100 * ease(t, 1041, 1069) ** 2, 0)
        words(c, t, 1003, 905, 463, 100, "For the counter", WHITE, "thin")
        words(c, t, 1011, 899, 670, 197, "Pickup.", LIME)
        c.restore()
    else:
        words(c, t, 1084, 111, 451, 103, "For the road", WHITE, "thin")
        words(c, t, 1090, 104, 657, 181, "Delivery.", LIME)
    handset(c, t)


def scooter(c, t):
    c.save()
    q = (t - 1140) / 60
    if t < 1155:
        c.translate(-601 + 119 * q, -112)
        cover(c, "ride", 2.17 - 0.49 * q)
    else:
        c.translate(-113 + 203 * q, 1)
        cover(c, "ride", 1.127)
    c.restore()
    words(c, t, 1156, 114, 470, 94, "At your door", WHITE, "thin")
    words(c, t, 1162, 106, 662, 158, "in 12 min.", LIME)


def tracking(c, t):
    light(c, t, 3)
    c.save()
    c.translate(-1200 * ease(t, 1286, 1309) ** 2, 0)
    words(c, t, 1213, 141, 471, 146, "Track it", WHITE, "thin")
    words(c, t, 1220, 131, 690, 244, "live.", LIME)
    c.restore()
    if t > 1309:
        words(c, t, 1309, 120, 453, 156, "19:42", WHITE, "thin")
        words(c, t, 1321, 118, 657, 175, "Delivered.", LIME)
    handset(c, t)


def promise(c, t):
    c.clear(color(CREAM))
    u = out(t, 1379, 21) * (1 - ease(t, 1425, 1440))
    for i in [-1, 1]:
        disc(c, 960 + i * (1547 - 697 * u), 550, 906, i * (21 + 69 * u + (t - 1380) * 0.24))
    v = out(t, 1392, 18)
    sprig(c, 960 + 1547 - 697 * u - 111, 539 - 490 * (1 - v), 238 * v, 48 * v + (t - 1392) * 0.24)
    centred(c, t, 1381, "Just as", 145, INK, 494, "rise", 12)
    centred(c, t, 1388, "ordered.", 189, INK, 664, "roll", 12)


def signoff(c, t):
    c.clear(color(LIME))
    u = out(t, 1440, 19)
    v = out(t, 1445, 16)
    width = label(None, "Ordering Intelligence", 0, 0, 141, INK, "title", 0, -141 * 0.046)
    left = 960 - (width + 214) / 2
    mark(c, 960 + (left + 83 - 960) * v, 511, 167 + 991 * (1 - u) ** 2, INK)
    words(c, t, 1457, left + 214, 558, 141, "Ordering Intelligence", INK, "title", 0, "rise", 11)
    label(c, "liive.studio", 960, 706, 47, INK, "title", 0.5, -1.8, ease(t, 1462, 1474))
