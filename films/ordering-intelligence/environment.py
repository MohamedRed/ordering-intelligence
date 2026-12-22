"""Light passes, practical kitchen inserts and the journey after dark."""

import skia as sk

from art import shade
from daylight import LINEAR, sunlight
from footage import PLATES
from ink import H, W, color
from motion import ease


def plate(c, key, t, alpha=1, blur=0, blend=sk.BlendMode.kSrcOver):
    image = sk.Image.open(str(PLATES / str(key) / f"{t:04}.jpg"))
    p = sk.Paint(Alphaf=alpha, BlendMode=blend)
    if blur:
        p.setImageFilter(sk.ImageFilters.Blur(blur, blur, sk.TileMode.kClamp))
    c.drawImageRect(image, sk.Rect.MakeWH(W, H), LINEAR, p)


def kitchen(c, t):
    u = ease(t, 948, 958) * (1 - ease(t, 1048, 1063))
    v = ease(t, 985, 1007)
    plate(c, 42481, t, u * (1 - 0.63 * v), 8 * v)
    shade(
        c,
        [(0, 0), (410, H)],
        [color("2A0606", 0.48 * u), color("510505", 0.53 * u), color("220106", 0.24 * u)],
        [0, 0.6, 1],
    )


def after_dark(c, t):
    c.clear(color("0F090D"))
    v = ease(t, 1238, 1273)
    plate(c, 11, t, 0.93, 1 + 7 * v)
    plate(c, 30, t, 0.09 + 0.16 * v, blend=sk.BlendMode.kScreen)
    shade(
        c,
        [(0, 0), (W, 550)],
        [color("180509", 0.78), color("330611", 0.33), color("691D0B", 0.09)],
        [0, 0.47, 1],
    )


def environment(c, t):
    if t < 62:
        focus = ease(t, 37, 57)
        mix = ease(t, 39, 62)
        if mix:
            sunlight(c, t, 1)
            shade(
                c,
                [(60, 50), (1830, 790)],
                [color("14040B", 0.53), color("55030A", 0.23), color("FF4711", 0.08)],
                [0, 0.55, 1],
            )
        plate(c, (1669, 42469, 42473)[min(t // 15, 2)], t, 1 - mix, focus * 23)
        shade(
            c,
            [(0, 220), (1610, 650)],
            [color("1A0703", 0.92 * (1 - mix)), color("370D02", 0.59 * (1 - mix)), color("471205", 0)],
            [0, 0.38, 1],
        )
    elif 948 <= t < 1065:
        if t < 958:
            sunlight(c, t, 1, 1 - ease(t, 948, 958))
        kitchen(c, t)
    elif 1230 <= t < 1350:
        after_dark(c, t)
    elif t < 1350 or t >= 1440:
        dark = (
            1
            - ease(t, 92, 113)
            + ease(t, 207, 231)
            - ease(t, 371, 393)
            + ease(t, 849, 871)
            - ease(t, 1048, 1065)
        )
        strength = 1 - 0.83 * ease(t, 1440, 1488)
        sunlight(c, t, dark, strength)
        # Warm bounce below the key with negative fill on the opposite side.
        if dark:
            shade(
                c,
                [(60, 50), (1830, 790)],
                [color("14040B", 0.53 * dark), color("55030A", 0.23 * dark), color("FF4711", 0.08 * dark)],
                [0, 0.55, 1],
            )


def finish(c, t):
    if 1350 <= t < 1440:
        sunlight(c, t, False, 0.81)
