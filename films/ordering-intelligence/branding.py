"""The four channel marks, sourced from Simple Icons 13.21.0."""

from functools import lru_cache
from pathlib import Path

import skia as sk

from ink import WHITE, box, paint

PALETTE = {
    "discord": ("5865F2", WHITE),
    "telegram": ("FFFFFF", "249FDC"),
    "snapchat": ("FFFC00", "090909"),
    "whatsapp": ("17B958", WHITE),
}


@lru_cache(None)
def glyph(key):
    src = Path(f"assets/logos/{key}.svg").read_text()
    src = src.replace("<path ", f'<path fill="#{PALETTE[key][1]}" ')
    dom = sk.SVGDOM.MakeFromStream(sk.MemoryStream.MakeCopy(src.encode()))
    dom.setContainerSize(sk.Size(24, 24))
    return dom


def logo(c, key, x, y, size):
    if size < 1:
        return
    c.save()
    c.translate(x, y)
    c.scale(size / 100, size / 100)
    p = paint("050915", 0.25)
    p.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle, 5))
    c.drawRoundRect(sk.Rect.MakeXYWH(-47, -42, 94, 94), 25, 25, p)
    box(c, -50, -50, 100, 100, 25, PALETTE[key][0])
    d = 76 if key == "telegram" else 68
    c.translate(-d / 2, -d / 2)
    c.scale(d / 24, d / 24)
    glyph(key).render(c)
    c.restore()
