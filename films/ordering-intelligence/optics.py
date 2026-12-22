"""Front glass, light sweeps, and camera-locked motion graphics."""

from functools import lru_cache

import numpy as np
import skia as sk

from art import linear, mipmap, shade
from ink import WHITE, color, paint
from interface import screen
from motion import SECOND, ease, frames, lift, project


@lru_cache(5)
def retina(ui, t):
    surf = sk.Surface(1536, 3316)
    c = surf.getCanvas()
    c.scale(4, 4)
    screen(c, ui, t)
    return surf.makeImageSnapshot().withDefaultMipmaps()


@lru_cache(6)
def phone(t):
    im = sk.Image.open(f".work/Duet/{t:04}.png")
    return im.makeRasterImage()


def transform(points, target):
    m = sk.Matrix()
    if not m.setPolyToPoly(list(map(tuple, points)), list(map(tuple, target))):
        raise ValueError("Degenerate screen")
    return m


def handset(c, t, ui=None, dx=0, dy=0, zoom=1, tilt=0):
    ui = ui or frames[t][0]
    quad = project(t).tolist()
    m = transform([(0, 0), (384, 0), (384, 829), (0, 829)], quad)
    c.save()
    c.translate(960 + dx, 540 + dy + lift(t))
    c.rotate(tilt)
    c.scale(zoom, zoom)
    c.translate(-960, -540)
    mask = sk.RRect.MakeRectXY(sk.Rect.MakeWH(384, 829), 53.4, 53.4)
    if frames[t][3] < 2000:
        shape = sk.Path()
        shape.addRRect(mask)
        shape.transform(m)
        shadow = paint("4B0C08", 0.19)
        shadow.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle, 61))
        c.save()
        c.translate(8, 38)
        c.drawPath(shape, shadow)
        c.restore()
    c.drawImage(phone(t), 0, 0, linear)
    c.save()
    c.concat(m)
    c.clipRRect(mask, True)
    key = t - {"host": 390, "queue": 150, "dispatch": 60}.get(ui, 0)
    if ui in {"channel", "telegram", "snap"}:
        key = 402
    if ui == "queue" and key < 854:
        key = 806
    if ui == "sam":
        key -= SECOND
    if ui == "cart":
        key = 646
    target = sk.Rect.MakeWH(384, 829)
    if ui == "mia" and t < 854:
        c.drawImageRect(retina("cart", 646), target, mipmap)
        c.save()
        c.translate(0, 829 * (1 - ease(t, 840, 854)))
        c.drawImageRect(retina(ui, key), target, mipmap)
        c.restore()
    elif 725 < t < 742:
        # Keep the status bar and restaurant lockup fixed during navigation.
        stride = 384 * ease(t, 725, 742)
        c.drawImageRect(retina("host", 259), target, mipmap)
        c.save()
        c.clipRect(sk.Rect.MakeLTRB(0, 114, 384, 808), True)
        c.translate(-stride, 0)
        c.drawImageRect(retina("host", 259), target, mipmap)
        c.translate(384, 0)
        c.drawImageRect(retina("cart", 646), target, mipmap)
        c.restore()
    elif 1192 < t < 1210:
        offset = 829 * ease(t, 1192, 1210)
        c.drawImageRect(retina("dispatch", 1132), target, mipmap)
        c.save()
        c.clipRect(sk.Rect.MakeLTRB(0, 829 - offset, 384, 829), True)
        c.drawImageRect(retina("tracking", max(1200, t)), target, mipmap)
        c.restore()
    else:
        c.drawImageRect(retina(ui, key), target, mipmap)
    # Softbox reflection travelling across the curved glass.
    a = frames[t][5]
    x = 118 + a * 9 + 51 * np.sin(t * 0.075)
    shade(
        c,
        [(x - 260, 90), (x + 178, 241)],
        [color(WHITE, 0), color("B6E6FF", 0.07 + 0.18 * (abs(a) / 87) ** 2), color(WHITE, 0)],
        [0, 0.47, 1],
    )
    # A warm overhead reflection catches the camera-side edge on turns.
    glint = sk.GradientShader.MakeRadial(
        (191 + 14 * a, -68 + frames[t][4] * 3),
        243,
        [color("FFF4DE", 0.49), color("FFB9A8", 0.18), color("FF8A63", 0)],
        [0, 0.39, 1],
    )
    c.drawPaint(sk.Paint(Shader=glint, BlendMode=sk.BlendMode.kScreen))
    c.drawRRect(mask, paint("FFF3DE", 0.21, 1.7))
    fade = min(0.94, abs(a / 88) ** 5)
    c.drawPaint(paint("071016", fade))
    c.restore()
    c.restore()
