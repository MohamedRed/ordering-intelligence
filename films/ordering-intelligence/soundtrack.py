"""Deliver the new soundtrack with the unmodified, verified H.264 stream."""

import hashlib
import json
import subprocess
import sys
from pathlib import Path

from score import arrange

from ink import END


def picture(path):
    raw = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "packet=pts_time,duration_time,data_hash",
            "-show_data_hash",
            "sha256",
            "-of",
            "json",
            path,
        ]
    )
    data = json.loads(raw)["packets"]
    if len(data) != END:
        raise ValueError("Unexpected picture duration")
    return hashlib.sha256(raw).hexdigest()


def deliver(master):
    original = picture(master)
    title = "Deep Urban"
    arrange()
    target = Path("Extra-Basil.mp4")
    tmp = Path(".work") / target.name
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-i",
            master,
            "-i",
            ".work/Basil.wav",
            "-map",
            "0:v:0",
            "-map",
            "1:a:0",
            "-c:v",
            "copy",
            "-c:a",
            "aac",
            "-b:a",
            "256k",
            "-metadata:s:a:0",
            f"handler_name={title} • Eugenio Mininni",
            "-metadata",
            "title=Extra Basil • Ordering Intelligence | Liive Studio",
            "-metadata",
            f"comment=Music: {title} by Eugenio Mininni via Mixkit",
            "-movflags",
            "+faststart",
            tmp,
        ],
        check=True,
    )
    if picture(tmp) != original:
        raise ValueError("Picture or timing changed")
    tmp.replace(target)
    print(target, original)


if __name__ == "__main__":
    deliver(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".work/Picture-Basil.mp4"))
