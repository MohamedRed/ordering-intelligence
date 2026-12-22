"""Two synthetic speakers. Their audio drives both waveform and subtitle timing."""

from functools import lru_cache
from math import pi, sin

import numpy as np
from scipy.io import wavfile
from scipy.signal import resample_poly

from art import mark, shade
from components import BG, CREAM, txt
from graphics import light, words
from ink import INK, LIME, WHITE, box, color, dot, line
from motion import ease

LINES = [(45, "welcome"), (106, "order"), (181, "ready")]


@lru_cache(None)
def speech(name):
    rate, a = wavfile.read(f"assets/voices/{name}.wav")
    assert rate == 24000
    audio = resample_poly(a.astype(float) / 32768, 2, 1)
    return audio


@lru_cache(None)
def envelope():
    mono = np.zeros(240 * 1600)
    for start, name in LINES:
        a = speech(name)
        mono[start * 1600 : start * 1600 + len(a)] = a
    return np.sqrt(np.mean(mono.reshape((-1, 400)) ** 2, axis=1))


def wave(c, t, x, y, w, h, col, n=49):
    signal = envelope()
    for i in range(n):
        u = i / (n - 1)
        if t < 45:
            peak = 0.65 * abs(sin(16 * u + t * 0.24) * sin(t * 0.105 + u * 6)) + 0.15
        else:
            k = int(t * 4 + (u - 0.5) * 57)
            peak = min(1, np.mean(signal[max(0, k - 2) : k + 2]) * 4) if 0 <= k < len(signal) else 0
        v = w / n * 0.53 + h * (0.15 + 0.85 * sin(pi * u) ** 0.94) * peak
        box(c, x + i * w / n, y - v / 2, w * 0.55 / n, v, w * 0.27 / n, col)


def voice(c, t):
    shade(
        c, [(0, 50), (190, 760)], [color("401317"), color("AE2F1F"), color(BG), color(BG)], [0, 0.32, 0.65, 1]
    )
    mark(c, 192, 110, 65, LIME)
    txt(c, "Otto Nice", 192, 194, 44, WHITE, "title", 0.5)
    txt(c, "AI voice ordering", 192, 228, 17, CREAM, "m", 0.5)
    wave(c, t, 40, 320, 304, 121, LIME)
    for i, (msg, start) in enumerate(
        [
            ("What can I get you?", 66),
            ("One Margherita", 108),
            ("for pickup, please.", 143),
            ("Ready in 12 min.", 182),
        ]
    ):
        v = ease(t, start, start + 24)
        if v:
            txt(c, msg[: round(v * len(msg))], 28, 454 + 57 * i, 32, LIME if i in [0, 3] else WHITE)
    if t >= 206:
        box(c, 27, 691, 330, 74, 38, LIME)
        txt(c, "Pickup   /   #043", 192, 737, 23, INK, "title", 0.5)
    else:
        dot(c, 192, 733, 34, "FD492C")
        line(c, [(178, 735), (182, 729), (202, 729), (206, 735)], WHITE, 5)


def ring(c, t):
    light(c, t, 4)
    z = ease(t, 32, 45)
    c.save()
    c.translate(960, 540 - 840 * z * z)
    wave(c, t, -601, -38, 1202, 366, LIME, 85)
    words(c, t, 0, 0, 275, 112, "Incoming call", WHITE, "title", 0.5, "spread", 10)
    c.restore()


def phone(c, t):
    from optics import handset

    light(c, t, 0)
    c.save()
    c.translate(-1140 * ease(t, 216, 234) ** 2, 0)
    words(c, t, 45, 119, 367, 87, "AI voice ordering", WHITE, "thin")
    for start, end, a, b in [
        (54, 107, "What can", "I get you?"),
        (107, 181, "One Margherita", "Pickup."),
        (181, 239, "Ready in", "12 min."),
    ]:
        if start <= t < end:
            c.save()
            c.translate(0, -135 * ease(t, end - 7, end))
            words(c, t, start, 115, 547, 123 if start == 107 else 164, a, LIME, span=8)
            words(c, t, start + 8, 111, 726, 172, b, INK, "title", 0, "roll", 10)
            c.restore()
    c.restore()
    handset(c, t)
