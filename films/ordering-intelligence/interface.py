"""Native resolution card coordinates rendered at four times scale."""

import skia as sk

from components import BG, txt
from guest import app, call, menu, sms, voice
from ink import INK, WHITE, box, color, dot, paint
from operations import dispatch, queue, tracking

VIEWS = {fn.__name__: fn for fn in [voice, app, menu, sms, call, queue, dispatch, tracking]}
STILLS = {
    "voice": 224,
    "app": 402,
    "sms": 402,
    "call": 402,
    "menu": 646,
    "queue": 806,
    "dispatch": 1124,
    "tracking": 1338,
}


def screen(c, name, t):
    c.clear(color(BG))
    VIEWS[name](c, t)
    dark = INK if name == "app" else WHITE
    stamp = (
        "19:42"
        if name == "tracking" and t >= 1316
        else {"dispatch": "19:30", "tracking": "19:38"}.get(name, "19:18")
    )
    txt(c, stamp, 38, 34, 14, dark, "b")
    box(c, 139, 12, 106, 31, 16, "050505")
    dot(c, 229, 27, 4, "131928")
    for i in range(4):
        box(c, 271 + i * 4, 31 - 2 * i, 3, 4 + 2 * i, 1, dark)
    for r in (4, 7, 10):
        c.drawArc(sk.Rect.MakeXYWH(302 - r, 34 - r, 2 * r, 2 * r), 225, 90, False, paint(dark, 1, 1.6))
    box(c, 318, 23, 23, 11, 3, dark, 0.65, 1)
    box(c, 320, 25, 19, 7, 2, dark)
    box(c, 342, 26, 1.5, 4, 0.7, dark, 0.6)
    box(c, 131, 815, 122, 4, 2, WHITE)


if __name__ == "__main__":
    for name, t in STILLS.items():
        s = sk.Surface(1536, 3316)
        c = s.getCanvas()
        c.scale(4, 4)
        screen(c, name, t)
        s.makeImageSnapshot().save(f"assets/app/{name}.png", sk.kPNG)
