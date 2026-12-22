# Service

A 50-second Ordering Intelligence concept film by Liive Studio. The cut combines the voice and menu sequences from Extra Basil with the group checkout story from Together. Two orders meet in the same kitchen, one for pickup and one for delivery.

The 1920 × 1080 master runs at 30 fps with a 48 kHz stereo mix. Each beat spans 15 frames. The call waveform follows the two speakers. The scan, transcripts, letter animation and route are drawn per frame. The handset and two printed cartons are Blender geometry. Photography is confined to thumbnails, product cards and avatars.

Otto, its menu, the screens, the map, the customers and the transactions are illustrative. Both voices are synthetic. No account, live call, charge or dispatch was used. The [scope notes](Scope.md) explain the product design and the limits of each channel.

## Editing

The local archive contains two editable Blender scenes. `Service.blend` holds the handset, camera, lighting and eight packed screen previews. `Packages.blend` holds the animated cartons with packed label textures. The phone scene intentionally has gaps where the final film cuts away. Python assembles the complete film. Python frames start at 0 and Blender frames at 1.

- `film.py` defines the shot order. `call.py`, `scan.py`, `opening.py`, `restaurant.py` and `delivery.py` draw the sequences.
- `motion.py` defines the camera path shared by Blender and the screen projection. Change handset motion here and rebuild the device scene to keep the glass and interface aligned.
- `interface.py`, `guest.py` and `operations.py` compose the screens. `optics.py` projects them at 4× working resolution. The social montage uses three instances of the same animated housing with separate interfaces.
- `cartons.py` builds the printed packaging. `parcels.py` stages and renders it.
- `graphics.py` supplies letter timings shared with `score.py`. `soundtrack.py` verifies that mixing preserves the picture packets and timestamps. `verify.py` decodes the film, checks both streams and measures registration in the phone shots.

## Rebuild

Run in this folder with Python 3.11, curl, FFmpeg and ffprobe. Dependencies and the original Mixkit recordings require a network connection. Both build commands replace their respective Blender files. Save manual changes separately or omit those commands to render from existing scenes.

```sh
python3.11 -m venv .work/env
source .work/env/bin/activate
python -m pip install -r requirements.txt
python interface.py
python product.py build
python product.py render
python parcels.py build
python parcels.py render
python film.py
python soundtrack.py
python verify.py
```

After rendering the geometry, use `python film.py 89 273 443 617 714 906 1002 1297 1415 1480` to inspect individual frames. For a new mix use `python soundtrack.py Service.mp4` and verify the result. The picture-only export is `.work/Picture-Service.mp4`.

## Credits and source assets

The included dialogue WAVs were synthesized locally with [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M), voices af_heart and am_michael. To regenerate only the dialogue, install `kokoro-onnx==0.4.9` in a separate environment and place [kokoro-v1.0.onnx and voices-v1.0.bin](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0) in `.work/speech`. Run `python speech.py`, check the timings in `call.py` and rebuild the picture and mix.

The four SVGs come from [Simple Icons 13.21.0](https://github.com/simple-icons/simple-icons/tree/13.21.0). Trademarks belong to their owners. No endorsement is implied. [Photos.md](Photos.md) records the earlier generated food and courier artwork. The portraits and handset are adapted from the studio’s previous film work. DM Sans is included with its OFL license.

Music is [Deep Urban by Eugenio Mininni](https://mixkit.co/free-stock-music/bass/), recut from 124 to 120 BPM. The [sound effects](https://mixkit.co/free-sound-effects/) include telephone, kitchen, paper, shutter, typing, notification, bell and motorbike recordings. See the [Mixkit licenses](https://mixkit.co/license/). The raw library files are excluded from the archive. Their downloads are checked against `audio-sources.json`.
