"""Colour and focal planes through chat, the invitation, and the cart."""

from itertools import pairwise
from math import sin

import skia as sk

from art import shade
from ink import color
from motion import ease

# Light position and colour travel together as the viewpoint passes the horizon.
DAWN = ("522536", "C54734", "F99358", "FFDBC0", "FFF6ED")
EMBER = ("290715", "850D26", "EC3022", "FF9F68", "FFF1D3")
WINE = ("100814", "270B20", "671324", "CE3521", "FF9958")
CREAM = ("EE9E74", "FAC7A6", "FFE1C5", "FFF0DB", "FFFAF6")
KEYS = [
    (383, WINE, 0.74),
    (417, EMBER, 0.79),
    (450, CREAM, 0.39),
    (488, CREAM, 0.35),
    (509, EMBER, 0.57),
    (536, EMBER, 0.50),
    (567, EMBER, 0.47),
    (588, EMBER, 0.43),
    (610, DAWN, 0.30),
    (637, CREAM, 0.28),
    (668, CREAM, 0.34),
    (695, WINE, 0.65),
    (742, WINE, 0.6),
    (772, DAWN, 0.29),
    (793, CREAM, 0.45),
    (848, CREAM, 0.4),
    (870, WINE, 0.7),
    (896, EMBER, 0.78),
    (920, EMBER, 0.69),
    (954, WINE, 0.55),
]


def blend(a, b, u):
    return sk.Color(*(round((1 - u) * int(a[i : i + 2], 16) + u * int(b[i : i + 2], 16)) for i in (0, 2, 4)))


def light(c, t):
    for (a, left, h), (b, right, k) in pairwise(KEYS):
        if a <= t < b:
            break
    u = ease(t, a, b)
    colors = [blend(l, r, u) for l, r in zip(left, right)]
    y = h + (k - h) * u
    x = 960 + 660 * sin(0.027 * t)
    alpha = ease(t, 385, 397) * (1 - ease(t, 932, 948))
    if alpha == 0:
        return
    if alpha < 1:
        c.saveLayerAlpha(None, round(255 * alpha))
    axis = 55 * sin(0.031 * t)
    shade(c, [(950 - axis, -45), (950 + axis, 1080)], colors, [0, y * 0.49, y, 0.35 + 0.65 * y, 1])
    for point, radius, tint, gain in [
        ((x, 1020), 1080, "FFE4BD", 0.31),
        ((2010 - x, 290), 1070, "6B0015", 0.18),
        ((1840, 935), 700, "FFB76E", 0.21),
    ]:
        sh = sk.GradientShader.MakeRadial(point, radius, [color(tint, gain), color(tint, 0)])
        c.drawPaint(sk.Paint(Shader=sh))
    if alpha < 1:
        c.restore()


def blurred(c, render, strength):
    if strength <= 0.01:
        render(c)
        return
    layer = sk.Surface(1920, 1080)
    render(layer.getCanvas())
    sigma = 23 * strength
    p = sk.Paint(ImageFilter=sk.ImageFilters.Blur(sigma, sigma, sk.TileMode.kClamp))
    c.drawImage(layer.makeImageSnapshot(), 0, 0, sk.SamplingOptions(), p)


def contact(c, x, y, width, opacity):
    c.save()
    c.translate(x, y)
    c.scale(width, 32)
    sh = sk.GradientShader.MakeRadial(
        (0, 0), 1, [color("40050B", opacity), color("50050A", opacity * 0.44), color("50050A", 0)], [0, 0.52, 1]
    )
    c.drawPaint(sk.Paint(Shader=sh))
    c.restore()
