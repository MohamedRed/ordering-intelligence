"""25 bars. One beat is 15 delivery frames at 120 bpm."""

from functools import lru_cache

import numpy as np
from scipy import signal
from scipy.io import wavfile

from edit import output_frame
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
        (70, 82, 92, 105, 0.47),
        (159, 174, 181, 201, 0.46),
        (264, 271, 282, 300, 0.44),
        (371, 384, 394, 413, 0.53),
        (494, 507, 515, 534, 0.47),
        (712, 722, 740, 765, 0.52),
        (872, 883, 901, 920, 0.55),
        (941, 962, 975, 998, 0.57),
        (1053, 1068, 1081, 1109, 0.61),
        (1221, 1230, 1242, 1263, 0.46),
        (1320, 1339, 1350, 1371, 0.44),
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

    # Paper, shutter, phone, chat, split payments, printed ticket and driver.
    hit(0, 2356, 0.12, 0.86)
    for t, rate in [(43, 1.08), (105, 1.24), (894, 0.96), (953, 0.89), (989, 1.23)]:
        hit(t, 2380, 0.11, rate, -0.05, 0.51)
    hit(91, 1433, 0.145, 0.94, 0.2)
    hit(345, 1791, 0.084, 1.4, 0, 0.6)
    for t, rate, pan in [(506, 1.03, -0.45), (509, 1.29, 0.45), (1058, 0.89, -0.52), (1067, 1.13, 0.52)]:
        hit(t, 2356, 0.106, rate, pan)
    hit(912, 1791, 0.115, 0.95, -0.26, 0.66)
    hit(924, 1791, 0.115, 1.27, 0.26, 0.66)
    hit(993, 444, 0.049, 1, 0, 2.1)
    hit(1225, 1606, 0.114, 0.91, 0.13, 1.27)
    hit(1350, 2380, 0.095, 0.79, -0.32, 0.46)
    hit(1366, 2380, 0.103, 0.95, 0.32, 0.53)
    hit(1372, 2933, 0.152, 0.95, 0.32, 0.45)
    hit(1442, 1791, 0.112, 0.71, 0, 1.38)
    # Exact shared letter cues and a separate rhythm for short title punches.
    for text, stamps in TYPED.values():
        for i, (ch, t) in enumerate(zip(text, stamps, strict=True)):
            if not ch.isspace():
                hit(
                    output_frame(t),
                    [1125, 2541, 2533][i % 3],
                    0.106 + 0.018 * (i % 2),
                    0.89 + 0.09 * (i % 4),
                    0.18 * (2 * i / len(text) - 1),
                    0.11,
                )
    for t in [6, 37, 123, 179, 223, 345, 389, 510, 548, 608, 768, 871, 955, 1061, 1122, 1180, 1237, 1458]:
        for i in range(3):
            hit(t + 2 * i, 1125 if i != 1 else 2541, 0.076 - 0.007 * i, 1 + 0.12 * i, -0.11 + 0.09 * i, 0.1)
    for t in [
        70,
        74,
        78,
        82,
        155,
        210,
        272,
        308,
        438,
        544,
        603,
        638,
        723,
        782,
        808,
        1011,
        1176,
        1213,
        1240,
        1449,
    ]:
        hit(t, 2577, 0.11, 0.86 + (t % 5) * 0.13, 0.06)
    for t in [165, 219, 363, 385, 443, 570, 690, 727, 825, 892, 961, 1063, 1295]:
        hit(t, 2356, 0.113, 0.89 + t % 5 * 0.11, -0.05)
    for t, rate in [
        (34, 1.64),
        (104, 1.54),
        (174, 1.32),
        (213, 1.72),
        (383, 1.58),
        (425, 1.59),
        (503, 1.38),
        (544, 1.56),
        (681, 1.57),
        (765, 1.65),
        (862, 1.52),
        (949, 1.48),
        (995, 1.71),
        (1057, 1.36),
        (1116, 1.68),
        (1167, 1.7),
        (1230, 1.61),
        (1350, 1.37),
        (1438, 1.2),
    ]:
        hit(t, 1489, 0.068, rate, 0, 1.39, 0.37 / rate)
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
    wavfile.write(".work/Ensemble.wav", SR, track.astype(np.float32))


if __name__ == "__main__":
    arrange()
