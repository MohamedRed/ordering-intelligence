"""Message, group invitation and social ordering."""

from math import cos, exp

import cv2 as cv
import skia as sk

from art import avatar, cover, disc, linear, rect, shade
from components import CREAM, RED
from graphics import light, out, words
from ink import INK, LIME, WHITE, box, color, dot, label, paint, pixels
from motion import ease
from optics import handset


def message(s, t):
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
    avatar(c, 0, -388, 0, 72)
    label(c, "Mia", -280, -14, 43, INK, "b", 0, -1.2)
    label(c, "Pizza tonight?", -283, 55, 61, INK, "title", 0, -2.5)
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


def host(c, t):
    light(c, t, 3)
    c.save()
    c.translate(0, -950 * ease(t, 171, 193) ** 2)
    words(c, t, 122, 121, 441, 117, "Group order", WHITE, "thin")
    words(c, t, 130, 122, 614, 110, "on", WHITE, "thin")
    words(c, t, 141, 282, 614, 162, "Discord", LIME)
    c.restore()
    if t >= 186:
        c.save()
        c.translate(-1150 * ease(t, 242, 262) ** 2, 0)
        words(c, t, 187, 121, 433, 134, "Invite via", WHITE, "thin")
        words(c, t, 209, 114, 622, 171, "WhatsApp", LIME)
        c.restore()
    handset(c, t)


def invitation(c, t):
    c.clear(color("0B3028"))
    q = out(t, 269, 17)
    exit = ease(t, 341, 361)
    c.save()
    c.translate(0, -1020 * exit**2)
    c.save()
    c.translate(886, 474 + 516 * (1 - q) - 121 * ease(t, 297, 320))
    c.scale(0.69 + 0.31 * q, 0.69 + 0.31 * q)
    avatar(c, 0, -511, -100, 86)
    box(c, -392, -192, 1002, 384, 85, WHITE)
    label(c, "Mia", -327, -88, 56, "136749", "b", 0, -1)
    label(c, "Join my order at Otto?", -326, 8, 88, INK, "title", 0, -4)
    box(c, -328, 54, 859, 95, 49, LIME)
    if t < 303:
        label(c, "Join group order", 106, 122, 53, INK, "title", 0.5, -2)
    else:
        label(c, "Sam joined", 106, 122, 53, INK, "title", 0.5, -2)
    if 293 < t < 314:
        a = ease(t, 293, 314)
        dot(c, 364, 101, 12 + 116 * a, INK, 1 - a, 5)
    c.restore()
    if t >= 306:
        v = out(t, 306, 16)
        c.save()
        c.translate(1214 + 670 * (1 - v) ** 2, 728)
        box(c, -313, -118, 560, 236, 81, "BBF9BD")
        avatar(c, 1, 364, -23, 86)
        label(c, "Sam", -252, -28, 50, "0B5140", "b", 0, -1)
        words(c, t, 319, -255, 71, 99, "I’m in!", INK)
        c.restore()
    c.restore()


def channels(c, t):
    light(c, t, 4)
    shade(c, [(0, 698), (0, 1080)], [color(INK, 0), color("100A07", 0.92)], [0, 1])
    for i, ui in enumerate(["snap", "telegram"]):
        z = out(t, 365 + i * 6, 31) * (1 - ease(t, 446 - i * 4, 470 - i * 4))
        if z > 0:
            side = i * 2 - 1
            handset(c, t, ui, side * 503 * z, -14 * z, 0.89, side * 7 * z)
    handset(c, t)
    a = 1 - ease(t, 437, 453)
    if a:
        c.save()
        c.translate(0, 152 * (1 - a))
        for i, (name, col) in enumerate(
            [("Snapchat", "FFF962"), ("Discord", "D1D7FF"), ("Telegram", "A7E8FF")]
        ):
            words(c, t, 382 + abs(i - 1) * 5, 457 + i * 503, 1031, 66, name, col, "title", 0.5, "spread", 10)
        c.restore()
