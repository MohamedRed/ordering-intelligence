"""25 bars. One beat is 15 delivery frames at 120 bpm."""

from functools import lru_cache

import numpy as np
from scipy import signal
from scipy.io import wavfile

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
        (138, 147, 205, 238, 0.47),
        (261, 269, 302, 323, 0.51),
        (473, 486, 505, 536, 0.66),
        (682, 692, 710, 735, 0.52),
        (812, 823, 839, 852, 0.53),
        (893, 904, 944, 975, 0.71),
        (1066, 1075, 1083, 1096, 0.46),
        (1130, 1144, 1157, 1175, 0.62),
        (1290, 1309, 1320, 1341, 0.44),
        (1423, 1438, 1457, 1499, 0.55),
    ]:
        s = slice(start * F, end * F)
        z = np.interp(np.arange(start * F, end * F) / F, [start, down, up, end], [0, amt, amt, 0])[:, None]
        track[s] = track[s] * (1 - z) + muted[s] * 0.62 * z
    track[-SR:] *= fade(SR)[::-1]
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

    # Physical details around the product shots.
    hit(0, 444, 0.053, 1, -0.07, 1.9)
    hit(0, 123, 0.064, 1.03, 0.03, 1.2)
    hit(5, 1791, 0.092, 1.24, 0.01, 0.49)
    hit(9, 1791, 0.07, 1.57, 0.05, 0.53)
    hit(15, 134, 0.111, 1.05, -0.26, 0.19)
    hit(30, 1433, 0.148, 0.94, 0.2)
    hit(46, 123, 0.065, 0.8, 0.18, 0.36)
    for t, rate, pos in [(62, 0.78, -0.28), (75, 0.96, 0.28), (1397, 0.82, -0.23), (1404, 0.98, 0.19)]:
        hit(t, 2933, 0.165, rate, pos, 0.42)
    for t, rate in [(716, 0.96), (778, 1.17)]:
        hit(t, 2380, 0.139, rate, 0, 0.51)
    hit(900, 123, 0.12, 0.76, 0, 1.84)
    hit(921, 134, 0.106, 1.14, 0.12, 0.21)
    hit(988, 931, 0.115, 1.24, -0.18, 1.46)
    hit(1134, 1606, 0.134, 0.83, 0.12, 1.34)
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
    for t in [69, 127, 189, 389, 494, 558, 691, 789, 934, 1006, 1091, 1161, 1215, 1385, 1458]:
        for i in range(3):
            hit(t + 2 * i, 1125 if i != 1 else 2541, 0.076 - 0.007 * i, 1 + 0.12 * i, -0.11 + 0.09 * i, 0.1)
    for t in [121, 182, 218, 299, 361, 552, 607, 690, 722, 855, 1117, 1211, 1449]:
        hit(t, 2577, 0.124, 0.86 + (t % 5) * 0.13, 0.06)
    for t in [4, 150, 270, 307, 375, 381, 492, 644, 815, 1086, 1123, 1316, 1407]:
        hit(t, 2356, 0.119, 0.89 + t % 5 * 0.11, -0.05)
    hit(732, 1791, 0.115, 0.95, -0.26, 0.66)
    hit(744, 1791, 0.115, 1.27, 0.26, 0.66)
    hit(303, 2356, 0.118, 1.19, 0.25)
    hit(717, 1489, 0.055, 1.98, 0, 0.85, 0.18)
    for t, rate in [
        (58, 1.6),
        (121, 1.57),
        (257, 1.14),
        (357, 1.73),
        (460, 1.53),
        (549, 1.63),
        (684, 1.42),
        (781, 1.69),
        (893, 1.71),
        (993, 1.22),
        (1077, 1.53),
        (1200, 1.6),
        (1386, 1.37),
        (1438, 1.2),
    ]:
        hit(t, 1489, 0.07, rate, 0, 1.39, 0.37 / rate)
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
    wavfile.write(".work/Together.wav", SR, track.astype(np.float32))


if __name__ == "__main__":
    arrange()
