"""Original twenty-second stereo cue. No samples or web services."""
import wave
import sys
import numpy as np

RATE = 48000
TAU = 2 * np.pi
mix = np.zeros((20 * RATE, 2))
rng = np.random.default_rng(42)


def clock(length):
    return np.arange(int(length * RATE)) / RATE


def place(start, signal, pan=0):
    i = int(start * RATE)
    section = mix[i:i + len(signal)]
    section += signal[:len(section), None] * np.sqrt([1-pan, 1+pan])


def freq(note):
    return 440 * 2 ** ((note-69)/12)


def pad(at, root, chord, length):
    t = clock(length + 1.1)
    env = np.minimum(t / .4, 1) * np.clip((length+1.1-t) / 1.25, 0, 1)
    for i, key in enumerate(chord):
        for sign in (-1, 1):
            phase = TAU * (freq(key) + sign * (.25+i*.08)) * t
            voice = np.sin(phase + .22*np.sin(phase*2+.6*t))
            place(at, .034 * env * voice, sign*.58)
    phase = TAU * freq(root) * t
    low = np.sin(phase) + .32*np.sin(2*phase) + .09*np.sin(3*phase)
    place(at, low * .16 * (1-np.exp(-22*t)) * np.exp(-.75*t) * env**.3)


def note(at, key, volume, decay=.32, pan=0):
    t = clock(decay*6)
    p = TAU * freq(key) * t
    wavelet = np.sin(p + .85*np.sin(2*p)*np.exp(-21*t))
    wavelet += .18*np.sin(3.005*p)*np.exp(-15*t)
    env = (1-np.exp(-470*t))*np.exp(-t/decay)
    for d, gain, pos in [(0, 1, pan), (.253, .2, -.68), (.505, .115, .63)]:
        place(at+d, gain*volume*wavelet*env, pos)


def air(at, length, level):
    t = clock(length)
    for sign in (-1, 1):
        n = rng.normal(size=len(t))
        colored = np.convolve(n, np.hanning(39)/10, mode='same')
        env = np.sin(np.pi*t/length)**3
        place(at, level*colored*env, sign*.72)


def tap(at, base, level):
    t = clock(.12)
    click = rng.normal(size=len(t)) * .38 * np.exp(-360*t)
    click += np.sin(TAU*base*t)*np.exp(-116*t)
    place(at, level*click, .3)


def hit(at):
    t = clock(.8)
    phase = TAU*(52*t + 2.6*(1-np.exp(-30*t)))
    place(at, .21*np.sin(phase)*np.exp(-8*t)*(1-np.exp(-300*t)))


for args in [
    (0, 38, [50,57,61,64,69], 3.9), (4, 35, [50,54,57,61], 3.87),
    (8, 31, [47,54,57,62], 1.89), (10, 33, [49,52,59,64], 1.92),
    (12, 35, [50,54,57,61], 1.91), (14, 31, [47,54,57,62], 2.6),
    (16.68, 38, [45,54,57,61,64], 3.0)
]:
    pad(*args)
for at in [0,4,6,8,9,10,11,12,13,14,16.72]:
    hit(at)
for j, (when, key) in enumerate([
    (.13,69),(.64,76),(1.65,73),(2.04,69),(2.62,66),
    (4.12,62),(4.48,69),(5.01,73),(5.76,78),(6.5,76),(7.25,73),
    (8.16,71),(8.5,74),(8.75,78),(9.5,81),(10.06,76),(10.75,73),
    (11.25,69),(11.5,71),(12.4,74),(12.77,78),(13.1,81),
    (16.75,62),(16.94,69),(17.15,76),(17.57,78),(18.12,81)
]):
    note(when,key,.077 if when<16 else .105,.32 if when<16 else .68,.31*np.sin(j*3.7))
for start in (3.55,7.55,10.1,13.1,16.03):
    air(start,1.05,.075)
for i in range(27):
    tap(4.46+i*.041,430+30*np.sin(i*.52),.025+.012*np.sin(i))
tap(5.61,275,.095)
for at in (9.93,12.31):
    tap(at,850,.18)
    tap(at+.068,560,.1)
note(14.08,78,.13,.28)
note(14.24,83,.145,.53)
mix *= np.clip((20-clock(20))/.94,0,1)[:,None]**1.6
mix = np.tanh(1.65*mix)
mix *= .85 / np.max(np.abs(mix))
with wave.open(sys.argv[1], 'wb') as stream:
    stream.setparams((2,2,RATE,0,'NONE','NONE'))
    stream.writeframes((mix*32767).astype('<i2').tobytes())
