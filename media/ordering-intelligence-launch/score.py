"""Compose the 20-second stereo cue and foley from oscillators and filtered noise."""
import sys
import wave
import numpy as np
from synth import RATE, mix, pad, hit, tap, note, air, clock, rise, pluck

for chord in [
    (0,37,[53,56,60,63,68],3.98),
    (4.05,41,[51,56,60,63,67],2.10),
    (6.18,32,[51,55,60,65],2.1),
    (8.31,39,[50,53,55,58,65],2.1),
    (10.44,37,[48,53,56,63,65],2.1),
    (12.57,34,[49,53,56,60,65],2.1),
    (14.7,39,[50,53,58,63,67],1.83),
    (16.67,32,[48,51,55,58,65,68],3.25)
]:
    pad(*chord)

for beat in [0,4.05,6.18,7.78,8.31,9.11,9.91,10.44,11.24,11.8,12.57,13.1,16.67]:
    hit(beat)
for i,(time,key) in enumerate([
    (.07,68),(.6,75),(.87,77),(1.94,72),(2.46,68),(2.73,65),
    (4.05,72),(4.58,68),(5.115,75),(5.38,77),(6.18,72),(7.24,67),
    (8.31,70),(9.11,75),(9.91,67),(10.44,68),(11.24,65),
    (11.8,72),(11.945,75),(12.57,70),(13.1,65),
    (16.67,56),(16.8,63),(16.94,68),(17.2,75),(17.47,77),(18.,72)
]):
    note(time,key,.089 if time<16 else .104,.39 if time<16 else .65,.3*np.cos(3.5*i))
for bar,sequence in enumerate([
    [53,60,68,63,56,60,63,72], [51,60,67,63,55,60,63,68],
    [51,58,65,63,55,58,67,63], [49,56,60,63,53,60,68,63]
]):
    for step,pitch in enumerate(sequence):
        when=4.05+(8*bar+step)*4/15
        pluck(when,pitch,.079 if step%2==0 else .05,.39*np.sin(step*2))
        if step%2:
            tap(when,2900,.026)

for time, duration, gain in [
    (.05,.89,.046),(3.49,1.1,.098),(5.72,1.75,.062),
    (9.36,1.8,.043),(12.32,1.27,.085),(15.82,1.49,.076)
]:
    air(time,duration,gain)
for time,pitch in [(4.05,68),(6.18,72),(11.8,68),(16.67,63),(16.67,75)]:
    rise(time,pitch,.95,.4 if pitch>65 else -.4)
tap(5.09,705,.084)
for time in [8.97,11.72]:
    tap(time,575,.18)
    tap(time+.061,1050,.11)
note(13.88,80,.147,.29,.18)
note(14.04,84,.135,.54,.29)

mix *= np.clip((20-clock(20))/.93,0,1)[:,None]**1.6
mix[:] = np.tanh(1.65*mix)
mix *= .88/np.max(np.abs(mix))
with wave.open(sys.argv[1],'wb') as stream:
    stream.setparams((2,2,RATE,0,'NONE','NONE'))
    stream.writeframes((mix*32767).astype('<i2').tobytes())
