"""Follow the shared cart into two independently lit checkout views."""

import skia as sk

from checkout import PAY
from graphics import words
from horizon import contact
from ink import WHITE, color
from motion import SECOND, ease, frames
from optics import handset
from studio import PAPER


def spill(c, t, i):
    # Bounce from the receipt acknowledgement catches the edge of the glass.
    clock = t + i * SECOND
    _, x, y, h, *_ = frames[clock]
    beat = PAY[i]
    pulse = ease(t, beat - 4, beat + 3) * (1 - ease(t, beat + 3, beat + 15))
    if pulse:
        sh = sk.GradientShader.MakeRadial(
            (x, y + 166),
            h * 0.64,
            [color("FFD397", 0.69 * pulse), color("FFA567", 0.28 * pulse), color("FF9849", 0)],
            [0, 0.55, 1],
        )
        c.drawPaint(sk.Paint(Shader=sh, BlendMode=sk.BlendMode.kScreen))
    strength = ease(t, 850, 866) * (1 - ease(t, 904, 916))
    if strength:
        contact(c, x, 1014, 300, 0.38 * strength)


def split(c, t):
    # The first phone continues the shared cart's camera path. The second emerges
    # from behind it while a single line of type expands into the space between.
    if t > 923:
        return
    c.save()
    leave = ease(t, 900, 915)
    c.translate(0, -920 * leave**2)
    words(c, t, 848, 952, 518, 248, "Split", WHITE, "title", 0.5, "spread", 10)
    words(c, t, 853, 957, 677, 149, "the bill.", PAPER, "thin", 0.5, "rise", 11)
    c.restore()
    for i in (1, 0):
        spill(c, t, i)
    # Match the rear phone to the cart on the first frame of the handoff.
    emerge = ease(t, 840, 851)
    centre = frames[t][1]
    other = frames[t + SECOND][1]
    zoom = 0.70 + 0.30 * emerge
    offset = (centre - other) * (1 - emerge) + (other - 960) * (1 - zoom)
    handset(c, t + SECOND, dx=offset, zoom=zoom)
    handset(c, t)
