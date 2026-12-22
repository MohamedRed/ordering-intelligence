"""Optional dialogue regeneration. See README for the model and voices."""

import wave

import numpy as np
from kokoro_onnx import Kokoro


def write(p, sr, x):
    with wave.open(p, "wb") as w:
        w.setparams((1, 2, sr, 0, "NONE", "NONE"))
        w.writeframes(x.tobytes())


def generate():
    k = Kokoro(".work/speech/kokoro-v1.0.onnx", ".work/speech/voices-v1.0.bin")
    for name, voice, text in [
        ("welcome", "af_heart", "Otto Pizza! What can I get you?"),
        ("order", "am_michael", "One margherita for pickup, please."),
        ("ready", "af_heart", "Ready in twelve minutes."),
    ]:
        x, sr = k.create(text, voice=voice, speed=1.08, lang="en-us")
        hits = np.flatnonzero(abs(x) > 0.018)
        x = x[max(0, hits[0] - 900) : hits[-1] + 1900]
        print(name, len(x) / sr, flush=True)
        write("assets/voices/" + name + ".wav", sr, (x * 30000 / np.max(abs(x))).astype("int16"))


if __name__ == "__main__":
    generate()
