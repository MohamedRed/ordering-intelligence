"""Original twenty-second stereo cue. No samples or web services."""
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
    for d, gain, pos in [(0, 1, pan), (.268, .19, -.68), (.536, .105, .63)]:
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
    phase = TAU*(51.91*t + 2.6*(1-np.exp(-30*t)))
    place(at, .21*np.sin(phase)*np.exp(-8*t)*(1-np.exp(-300*t)))


def rise(at, key, length, pan):
    t = clock(length)
    f = TAU * freq(key)
    tone = np.sin(f*t+.27*np.sin(2*f*t)) + .24*np.sin(2.005*f*t)
    envelope = np.exp(-7*(1-t/length))*np.clip((length-t)*55,0,1)
    place(at-length, .075*tone*envelope, pan)


def pluck(at, key, gain, pan):
    t = clock(.8)
    p = TAU * freq(key) * t
    amp = (1-np.exp(-350*t))*np.exp(-t*8)
    lead = np.sin(p + 1.8*np.exp(-t*29)*np.sin(p))
    lead += .24*np.sin(p*2.001)*np.exp(-t*4)
    place(at, lead*amp*gain, pan)
    place(at+.4, lead*amp*gain*.17, -pan)
