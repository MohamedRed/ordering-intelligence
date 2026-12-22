"""25 bars. One beat is 15 delivery frames at 120 bpm."""

from functools import lru_cache

import numpy as np
from scipy import signal
from scipy.io import wavfile

from call import LINES, speech
from graphics import TYPED
from recordings import DURATION, SR, F, fade, recording


def music():
    song = recording(623)
    track = np.zeros((DURATION, 2))
    cursor = 0
    # Recut the 124 bpm original at phrase boundaries. Breaks for invites and the kitchen.
    for start, bars in [(0, 2), (6, 2), (8, 4), (4, 1), (12, 2), (16, 4), (46, 2), (88, 6), (136, 2)]:
        n = bars * SR * 2
        a = round(start * SR * 240 / 124)
        b = round((start + bars) * SR * 240 / 124)
        section = signal.resample_poly(song[a : b + 3], 31, 30, axis=0, window=("kaiser", 10))[:n]
        section[:142] *= fade(142)
        section[-504:] *= fade(504)[::-1]
        track[cursor : cursor + n] = section
        cursor += n
    assert cursor == DURATION
    muted = signal.sosfilt(signal.butter(2, 850, fs=SR, output="sos"), track, axis=0)
    for start, down, up, end, amt in [
        (0, 1, 12, 37, 0.36),
        (36, 46, 222, 240, 0.58),
        (264, 271, 282, 300, 0.60),
        (562, 576, 607, 627, 0.45),
        (682, 692, 710, 735, 0.52),
        (842, 853, 871, 890, 0.55),
        (928, 945, 989, 1012, 0.5),
        (1118, 1139, 1157, 1175, 0.62),
        (1290, 1309, 1320, 1341, 0.44),
        (1423, 1438, 1457, 1499, 0.55),
    ]:
        s = slice(start * F, end * F)
        z = np.interp(np.arange(start * F, end * F) / F, [start, down, up, end], [0, amt, amt, 0])[:, None]
        track[s] = track[s] * (1 - z) + muted[s] * 0.62 * z
    track[-SR:] *= fade(SR)[::-1]
    track *= np.interp(np.arange(DURATION) / F, [0, 34, 44, 219, 238], [1, 1, 0.31, 0.31, 1])[:, None]
    return track * 0.32


@lru_cache(None)
def sample(n):
    raw = recording(n).mean(axis=1)
    i = max(0, np.argmax(abs(raw) > np.max(abs(raw)) * 0.048) - 110)
    return raw[i:]


def effects():
    fx = np.zeros((DURATION, 2))

    def hit(t, n, peak, rate=1, pan=0, length=0.27, lead=0):
        audio = signal.resample_poly(sample(n)[: int(SR * length)], 100, round(rate * 100))
        audio *= peak / np.max(abs(audio))
        m = min(int(SR * 0.09), len(audio) // 3)
        audio[:80] *= fade(80)[:, 0]
        audio[-m:] *= fade(m)[::-1, 0]
        a = round(t * F - lead * SR)
        b = min(DURATION, a + len(audio))
        fx[a:b] += audio[: b - a, None] * np.sqrt([1 - pan, 1 + pan])

    # Phone, scan passes, kitchen, courier and the two boxes touching down.
    for t in [2, 20]:
        hit(t, 1350, 0.117, 1.08, 0, 0.47)
    hit(42, 2577, 0.11)
    hit(240, 2380, 0.113, 1.1, -0.05, 0.48)
    hit(271, 1433, 0.145, 0.94, 0.2)
    hit(300, 2380, 0.104, 1.23, -0.2, 0.33)
    hit(864, 2380, 0.137, 0.96, 0, 0.51)
    hit(930, 444, 0.049, 1, 0, 2.4)
    hit(1195, 1606, 0.114, 0.91, 0.13, 1.27)
    for t, rate, pan in [(1337, 0.79, -0.31), (1372, 0.95, 0.32)]:
        hit(t - 6, 2380, 0.103, rate, pan, 0.53)
        hit(t, 2933, 0.152, rate, pan, 0.45)
    hit(1442, 1791, 0.112, 0.71, 0, 1.38)
    # Exact shared letter cues and a separate rhythm for short title punches.
    for text, stamps in TYPED.values():
        for i, (ch, t) in enumerate(zip(text, stamps, strict=True)):
            if not ch.isspace():
                hit(
                    t,
                    [1125, 2541, 2533][i % 3],
                    0.106 + 0.018 * (i % 2),
                    0.89 + 0.09 * (i % 4),
                    0.18 * (2 * i / len(text) - 1),
                    0.11,
                )
    for t in [245, 319, 409, 516, 579, 747, 843, 938, 1068, 1149, 1215, 1458]:
        for i in range(3):
            hit(t + 2 * i, 1125 if i != 1 else 2541, 0.076 - 0.007 * i, 1 + 0.12 * i, -0.11 + 0.09 * i, 0.1)
    for t in [266, 271, 276, 350, 514, 573, 608, 693, 752, 778, 1004, 1146, 1183, 1210, 1449]:
        hit(t, 2577, 0.116, 0.86 + (t % 5) * 0.13, 0.06)
    for t in [206, 407, 413, 540, 660, 697, 795, 862, 932, 1265]:
        hit(t, 2356, 0.113, 0.89 + t % 5 * 0.11, -0.05)
    hit(882, 1791, 0.115, 0.95, -0.26, 0.66)
    hit(894, 1791, 0.115, 1.27, 0.26, 0.66)
    for t, rate in [
        (44, 1.57),
        (236, 1.38),
        (300, 1.54),
        (389, 1.42),
        (480, 1.7),
        (510, 1.54),
        (651, 1.57),
        (735, 1.65),
        (830, 1.52),
        (930, 1.48),
        (1040, 1.62),
        (1137, 1.7),
        (1200, 1.6),
        (1320, 1.37),
        (1438, 1.2),
    ]:
        hit(t, 1489, 0.07, rate, 0, 1.39, 0.37 / rate)
    for start, name in LINES:
        voice = signal.sosfilt(signal.butter(2, 100, "highpass", fs=SR, output="sos"), speech(name))
        voice *= 0.089 / np.sqrt(np.mean(voice**2))
        fx[start * F : start * F + len(voice)] += (0.35 * np.tanh(voice / 0.35))[:, None]
    return fx


def arrange():
    track = music() + effects()
    track[:100] *= fade(100)
    track[-12400:] *= fade(12400)[::-1]
    track = signal.sosfilt(signal.butter(2, 25, "highpass", fs=SR, output="sos"), track, axis=0)
    track *= 1.82
    print("Premaster peak", np.max(abs(track)))
    if np.max(abs(track)) > 0.89:
        raise ValueError("Insufficient headroom")
    wavfile.write(".work/Service.wav", SR, track.astype(np.float32))


if __name__ == "__main__":
    arrange()
