"""Incoming call, pizza count, transcript and channel handoff."""

from math import cos, exp

import cv2 as cv
import skia as sk

from art import cover, disc, linear, mark, rect, shade, sprig
from components import CREAM, RED
from graphics import centred, light, out, words
from ink import INK, LIME, WHITE, box, color, label, paint, pixels
from motion import ease
from optics import handset


def call(s, t):
    c = s.getCanvas()
    starts = [0, 15, 23, 30, 45, 60]
    i = sum(t >= v for v in starts) - 1
    u = (t - starts[i]) / (starts[i + 1] - starts[i])
    if i == 2:
        c.clear(color(RED))
        disc(c, 974, 495, 1490 + 143 * u, 22 + 19 * u)
    else:
        cover(c, ["oven", "basil", "", "ride", "oven"][i], 1.24 - 0.18 * u, (-1) ** i * (1.6 - 1.5 * u))
    if t < 3:
        return
    k = (t - 3) / 30
    z = (1 - exp(-11 * k) * cos(13 * k)) * (1 - 0.18 * ease(t, 17, 39)) * (1 - ease(t, 51, 60))
    if z < 0.01:
        return
    bg = cv.resize(pixels(s), (240, 135), interpolation=cv.INTER_AREA)
    frost = sk.Image.fromarray(cv.GaussianBlur(bg, (0, 0), 3.8), colorType=sk.ColorType.kBGRA_8888_ColorType)
    c.save()
    c.translate(960, 510 + 30 * out(t, 3))
    c.scale(z, z)
    glass = sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(-500, -114, 1000, 228), 66, 66)
    shadow = paint("240800", 0.42)
    shadow.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle, 35))
    c.drawRRect(glass, shadow)
    c.save()
    c.clipRRect(glass, True)
    c.save()
    c.resetMatrix()
    c.drawImageRect(frost, rect, linear)
    c.restore()
    shade(c, [(0, -118), (0, 128)], [color("FFFCF0", 0.88), color(WHITE, 0.68)], [0, 1])
    c.restore()
    p = paint(WHITE, 0.8, 5)
    x = -740 + 1420 * ease(t, 10, 43)
    p.setShader(
        sk.GradientShader.MakeLinear(
            [(x - 200, -100), (x + 200, 100)], [color(WHITE, 0.2), color(WHITE), color(WHITE, 0.2)], [0, 0.5, 1]
        )
    )
    c.drawRRect(glass, p)
    box(c, -456, -68, 136, 136, 34, INK)
    mark(c, -388, 0, 108, LIME)
    label(c, "Otto Nice", -280, -14, 43, INK, "b", 0, -1.2)
    label(c, "Incoming order", -283, 55, 61, INK, "title", 0, -2.5)
    label(c, "now", 438, -11, 34, INK, "m", 1)
    c.restore()


def two(c, t):
    c.clear(color(CREAM))
    u = ease(t, 101, 120)
    for i in range(2):
        z = out(t, 59 + 13 * i, 20)
        d = 650 * z * (1 + 0.2 * u)
        disc(
            c, 960 + (2 * i - 1) * (381 + 800 * u * u), 427 + 950 * (1 - z), d, (-1) ** i * (54 * z + t * 0.21)
        )
    words(c, t, 67, 960, 949 + 200 * u, 163, "Two Margheritas.", INK, "title", 0.5, "roll", 17)


def voice(c, t):
    light(c, t, 0)
    c.save()
    c.translate(-1200 * ease(t, 237, 258) ** 2, 0)
    words(c, t, 126, 137, 357, 78, "AI takes the call.", WHITE, "thin")
    words(c, t, 144, 126, 544, 158, "Extra basil.", LIME)
    leaf = out(t, 164, 15)
    sprig(c, 862, 498 + 86 * (1 - leaf), 110 * leaf, -33 + 62 * leaf)
    words(c, t, 190, 125, 720, 173, "On one.", INK)
    c.restore()
    handset(c, t)


def verbs(c, t):
    i = (t - 270) // 30
    start = 270 + 30 * i
    bg, fg = [(LIME, INK), (INK, WHITE), (RED, CREAM)][i]
    c.clear(color(bg))
    z = 1 + 0.056 * ease(t, start, start + 25) + 2.42 * ease(t, start + 23, start + 32) ** 3
    c.save()
    c.translate(960, 540)
    c.scale(z, z)
    c.translate(-960, -540)
    centred(c, t, start - 1, ["Call.", "Text.", "Tap."][i], 354, fg, 647, "roll", 9)
    c.restore()


def channels(c, t):
    light(c, t, 4)
    for i, ui in enumerate(["call", "sms"]):
        z = out(t, 369 + i * 6, 33) * (1 - ease(t, 441 - i * 4, 469 - i * 4))
        if z > 0:
            side = i * 2 - 1
            handset(c, t, ui, side * 483 * z, 30 * z, 0.94, side * 8 * z)
    handset(c, t)
