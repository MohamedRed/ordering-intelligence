"""Shared frame clock and digest-checked local audio cache."""

import hashlib
import json
import subprocess
from functools import lru_cache
from pathlib import Path

import numpy as np

from ink import END, FPS

SR = 48000
F = SR // FPS
DURATION = END * F
SOURCES = json.loads(Path("audio-sources.json").read_text())


@lru_cache(None)
def recording(key):
    name, url, digest = SOURCES[str(key)]
    path = Path(".work/music" if key == 623 else ".work/sfx") / Path(url).name
    if not path.exists():
        path.parent.mkdir(exist_ok=True, parents=True)
        subprocess.run(["curl", "-fsSL", url, "-o", path], check=True)
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Check the source for {name} before rendering")
    audio = subprocess.check_output(
        ["ffmpeg", "-loglevel", "error", "-i", path, "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"]
    )
    return np.frombuffer(audio, np.float32).reshape(-1, 2)


def fade(n):
    return (np.sin(np.linspace(0, np.pi / 2, n)) ** 2)[:, None]
