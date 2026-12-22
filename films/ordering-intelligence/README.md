# Together

A 50-second Ordering Intelligence concept film by Liive Studio. The picture runs at 1920 × 1080, 30 fps. The stereo mix uses 48 kHz audio. A beat lands every 15 frames.

## The story

Mia starts a group order on Discord and shares an invitation through WhatsApp. Sam joins her cart. Both choose a €12 Margherita from Otto Nice. Sam asks for extra basil. With the €3 delivery fee each pays €13.50 and the kitchen receives one €27 ticket, #042. The AI call for counter pickup is a separate ticket, #043. The app order is #044.

Otto, the social interfaces, prices, map, orders, payment confirmations, timings and delivery are illustrative. The 12 minutes on the scooter shot reflect a fictional trip from 19:30 to 19:42. No social account was accessed and no transaction was made. The earlier Extra Basil edit explores voice capture, menu scanning and local pricing.

See [the scope notes](Scope.md) for the product decisions and [the art prompts](Photos.md) for the generated stills. The illustrated guest portraits come from the studio’s generated sports film assets. The handset model and the drawing, projection and verification utilities were adapted from the studio's prior film work.

## Edit the film

The supplied archive includes `Together.blend` for Blender 5.0. It contains an animated 3D handset, camera, lighting and six packed screen previews. Its transparent gaps are intentional. The complete edit is assembled in Python. Frames in Python start at 0, Blender at 1.

- `motion.py` controls the camera and handset. `product.py` builds the editable Blender scene and renders the housing. Change the camera in the motion source so the screen projection stays aligned.
- `guest.py`, `operations.py` and `interface.py` render the guest, staff and delivery views at 4× resolution. `optics.py` maps them onto the glass and adds reflections.
- `film.py` holds the cut list. `opening.py`, `restaurant.py` and `delivery.py` draw each sequence. `graphics.py` supplies the per-letter cues shared with `score.py`.
- `soundtrack.py` adds the mix and checks compressed frame hashes and timestamps. `verify.py` checks duration, audio, frame count and screen registration against projected device corners.

## Build

Run in this folder with Python 3.11, curl, FFmpeg and ffprobe. The first build needs a network connection for dependencies and Mixkit audio. The build command replaces the Blender scene. Save manual edits separately first. When working from an edited scene in the archive, skip the build step to retain the edits.

```sh
python3.11 -m venv .work/env
source .work/env/bin/activate
python -m pip install -r requirements.txt
python interface.py
python product.py build
python product.py render
python film.py
python soundtrack.py
python verify.py
```

For an audio-only edit use `python soundtrack.py Together.mp4` and then verify again. The picture-only render is `.work/Picture-Basil.mp4`. After the 3D pass, preview individual frames with `python film.py 215 402 665 738 857 973 1130 1356 1415 1480`.

## Credits

Music is [Deep Urban by Eugenio Mininni](https://mixkit.co/free-stock-music/bass/), edited from 124 to 120 BPM. The [sound effects](https://mixkit.co/free-sound-effects/) include kitchen ambience, message alerts, dish, shutter, typing, paper, service bell and motorbike recordings. See the [Mixkit music and sound effect licenses](https://mixkit.co/license/). Source recordings are excluded. The local audio cache is checked against `audio-sources.json`. DM Sans is included with its OFL license.
