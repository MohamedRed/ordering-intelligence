"""Animated projections of the window and olive branches, at two focal distances."""

from math import cos, pi, sin

import skia as sk

from ink import H, W, color

LINEAR = sk.SamplingOptions(sk.FilterMode.kLinear)


def diffuse(c, surface, sigma, strength):
    snap = surface.makeImageSnapshot()
    p = sk.Paint(Alphaf=strength, ImageFilter=sk.ImageFilters.Blur(sigma, sigma, sk.TileMode.kClamp))
    out = sk.Surface(640, 360)
    out.getCanvas().drawImage(snap, 0, 0, sk.SamplingOptions(), p)
    c.drawImageRect(out.makeImageSnapshot(), sk.Rect.MakeWH(W, H), LINEAR)


def branch(c, t, x, y, theta, length, width, seed, depth, paint):
    c.save()
    c.translate(x, y)
    c.rotate(theta + sin(t * 0.042 + seed) * 2.4)
    stem = sk.Paint(paint)
    stem.setStrokeWidth(width)
    stem.setStrokeCap(sk.Paint.kRound_Cap)
    c.drawLine(0, 0, length, 0, stem)
    for i in range(1, 8):
        u = i / 8
        side = 1 if i % 2 else -1
        phase = seed + 3.8 * i
        if depth and i in (2, 5, 6, 7):
            branch(
                c,
                t,
                u * length,
                0,
                side * (26 + i * 3),
                length * (0.62 + 0.1 * cos(phase)),
                width * 0.53,
                phase,
                depth - 1,
                paint,
            )
        elif not depth:
            c.save()
            c.translate(u * length, 0)
            c.rotate(side * (39 + 15 * sin(phase) + 4 * sin(t * 0.045 + phase)))
            a = length * (0.28 + 0.12 * sin(phase))
            c.drawOval(sk.Rect.MakeXYWH(-1, -0.125 * a, a, 0.25 * a), paint)
            c.restore()
    c.restore()


def sunlight(c, t, night, amount=1):
    # Camera-relative parallax with the distant window moving more slowly.
    phase = t * 0.012
    sky = sk.Surface(640, 360)
    w = sky.getCanvas()
    w.clear(color("28050B" if night else "6A2E24"))
    w.translate(58 * sin(phase * 0.61), 3 * cos(phase))
    w.skew(-0.51 + 0.16 * cos(phase * 0.52), 0.065)
    cut = sk.Paint(BlendMode=sk.BlendMode.kClear, AntiAlias=True)
    for x in (-337, 26, 389, 752):
        w.drawRoundRect(sk.Rect.MakeXYWH(x, -122, 292, 800), 146, 185, cut)
    diffuse(c, sky, 15, amount * (0.20 + 0.32 * night))
    leaves = sk.Surface(640, 360)
    a = leaves.getCanvas()
    a.clear(sk.ColorTRANSPARENT)
    ink = sk.Paint(Color=color("250409" if night else "481C16"), AntiAlias=True)
    branch(
        a,
        t,
        -65,
        -80 + 28 * cos(phase),
        44 + 12 * sin(phase * 0.83),
        210 + 24 * cos(phase * 0.73),
        9,
        pi,
        2,
        ink,
    )
    branch(a, t, 720, 408 + 23 * sin(phase), -132 + 8 * sin(phase), 160 - 42 * cos(phase * 0.59), 8, 7, 2, ink)
    diffuse(c, leaves, 6 + 2 * cos(phase * 0.8), amount * ((0.20 + 0.24 * night) * (0.78 + 0.22 * sin(phase))))
