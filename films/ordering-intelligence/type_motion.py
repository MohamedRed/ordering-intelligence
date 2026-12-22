"""Kern at the display font’s optical size before animating each letter."""

from functools import lru_cache
from pathlib import Path

import skia as sk
import uharfbuzz as hb

from ink import font, paint
from motion import ease

TYPE = hb.Face(Path("assets/app/DMSans.ttf").read_bytes())
WEIGHTS = {"thin": 397, "title": 530, "heavy": 640}


@lru_cache(1024)
def shape(text, face):
    f = hb.Font(TYPE)
    f.set_variations({"wght": WEIGHTS[face], "opsz": 40})
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(f, buf, {"kern": True, "liga": False, "clig": False})
    assert len(buf.glyph_infos) == len(text), text
    x = 0.0
    letters = []
    tracking = {"thin": -0.029, "title": -0.036, "heavy": -0.041}[face]
    for ch, p in zip(text, buf.glyph_positions, strict=True):
        letters.append((ch, x + p.x_offset / TYPE.upem))
        x += p.x_advance / TYPE.upem + tracking + (0.016 if ch == " " else 0)
    return letters, x - tracking


def length(text, size, face="title"):
    return shape(text, face)[1] * size


def set_line(c, t, start, x, y, size, text, col, face, align, mode, span, typed):
    if t < start:
        return
    letters, width = shape(text, face)
    ft = font("display_" + face, size)
    x -= align * size * width
    if typed:
        assert text == typed[0], text
    for i, (ch, offset) in enumerate(letters):
        if ch == " ":
            continue
        u = i / max(1, len(text) - 1)
        if typed:
            a = ease(t, typed[1][i] - 1, typed[1][i] + 3)
            shift = 0
        else:
            a = 1 - (1 - ease(t, start + u * span * 0.46, start + u * span * 0.46 + span)) ** 2
            shift = size * (0.33 if mode == "rise" else 0.56) * (1 - a)
        if a <= 0:
            continue
        dx = 0
        if mode == "spread":
            dx = (u - 0.5) * size * 1.08 * (1 - a)
            shift *= 0.2
        p = paint(col, min(1, a * 1.6))
        if a < 0.94 and not typed:
            p.setMaskFilter(
                sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle, max(0.3, (1 - a) * size * 0.033))
            )
        c.drawString(ch, x + size * offset + dx, y + shift, ft, p)
