"""Vector typography and geometry in optical pixels."""

from functools import lru_cache

import skia as sk

W, H, FPS, END = 1920, 1080, 30, 1500
INK, LIME, WHITE = "191815", "FFE0AB", "FFFFFF"


def color(hexcode, a=1):
    return (round(255 * min(1, max(0, a))) << 24) | int(hexcode, 16)


def paint(hexcode, a=1, stroke=0):
    p = sk.Paint(Color=color(hexcode, a), AntiAlias=True)
    if stroke:
        p.setStyle(sk.Paint.kStroke_Style)
        p.setStrokeWidth(stroke)
        p.setStrokeCap(sk.Paint.kRound_Cap)
        p.setStrokeJoin(sk.Paint.kRound_Join)
    return p


def box(c, x, y, w, h, r, col, a=1, stroke=0):
    c.drawRoundRect(sk.Rect.MakeXYWH(x, y, w, h), r, r, paint(col, a, stroke))


def line(c, pts, col, weight=2, a=1):
    path = sk.Path()
    path.moveTo(*pts[0])
    for v in pts[1:]:
        path.lineTo(*v)
    c.drawPath(path, paint(col, a, weight))


def dot(c, x, y, r, col, a=1, stroke=0):
    c.drawCircle(x, y, r, paint(col, a, stroke))


@lru_cache(None)
def face(f):
    var = sk.FontArguments.VariationPosition
    coords = var.Coordinates(
        [
            var.Coordinate(int.from_bytes(name, "big"), value)
            for name, value in [
                (
                    b"wght",
                    {
                        "r": 400,
                        "m": 510,
                        "b": 680,
                        "title": 490,
                        "heavy": 710,
                        "thin": 370,
                        "display_thin": 397,
                        "display_title": 530,
                        "display_heavy": 640,
                    }[f],
                ),
                (b"opsz", 40 if f.startswith("display_") or f in ("title", "heavy", "thin") else 12),
            ]
        ]
    )
    tf = sk.Typeface.MakeFromFile("assets/app/DMSans.ttf")
    return tf.makeClone(sk.FontArguments().setVariationDesignPosition(var(coords)))


def font(f, size):
    v = sk.Font(face(f), size)
    v.setSubpixel(True)
    v.setLinearMetrics(True)
    v.setHinting(sk.FontHinting.kNone)
    return v


def label(c, txt, x, y, size, col=INK, f="b", align=0, track=0, a=1):
    ft = font(f, size)
    w = ft.measureText(txt) + track * (len(txt) - 1)
    if c is None:
        return w
    x -= align * w
    ink = paint(col, a)
    if track == 0:
        c.drawString(txt, x, y, ft, ink)
    else:
        for ch in txt:
            c.drawString(ch, x, y, ft, ink)
            x += ft.measureText(ch) + track
    return w


def pixels(s):
    return s.makeImageSnapshot().toarray(colorType=sk.ColorType.kBGRA_8888_ColorType)
