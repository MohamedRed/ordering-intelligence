# Rosso

A 50-second Ordering Intelligence concept film by Liive Studio. Otto scans a printed menu and publishes it. Customers see two ways to order from that same menu. Jo phones in a pickup order. Mia starts a shared cart on Discord, and Sam joins through a WhatsApp link. Their platform marks stay with their portraits, the kitchen ticket and the two delivery labels. Two orders meet in the same kitchen, one for pickup and one for delivery.

The 1920 × 1080 master runs at 30 fps with a 48 kHz stereo mix. Each beat spans 15 frames. The call waveform pulses in time with the music. An animated transcript shows how the AI handles a call. The mix contains music and sound effects only. The scan, transcripts, letter animation and route are drawn per frame. The handset, curved menu card and two printed cartons are Blender geometry. Photography is confined to thumbnails, product cards and avatars.

Otto, its menu, the screens, the map, the customers and the transactions are illustrative. No account, live call, charge or dispatch was used. The [scope notes](Scope.md) explain the product design and the limits of each channel.

## Design

The paper menu and the red print on the pizza boxes set the palette. The opening moves from a close view of the print to the full menu in a single Blender shot. The call brings the phone up between two parts of a sentence. Later, the same device crosses to make room for each person’s name. The cut retains the timing and music from One Menu.

The comparison reel is a separate private review file. Its reference material is excluded from the film, editable sources and repository.

## Editing

The local archive contains three editable Blender scenes. `Rosso.blend` holds the handset, camera, lighting and eight packed screen previews. `Rosso-Menu.blend` holds the curved menu mesh and its packed print texture. `Origins-Packages.blend` holds the animated cartons with packed label textures. The Blender files retain the source shot timings, with gaps between shots. Python assembles the film in its new order. To find an output frame in Blender, use the value of `edit.source_frame(t)` plus one. The standalone animated titles are drawn directly in Python.

- `edit.py` defines the shot order. Each clip specifies its first output frame and, for footage, the first source frame to play. `output_frame` places source letter sounds back on the finished timeline.
- `studio.py` interpolates the lighting across shot boundaries. `type_motion.py` uses HarfBuzz to position the display type before animating the letters individually.
- `transitions.py` overlaps the shots with animated typography. The opening word change lives in `scan.py` so the same word stays on screen during the camera move.
- `film.py` assembles the layers and rejects uncovered pixels. `call.py`, `scan.py`, `opening.py`, `restaurant.py` and `delivery.py` draw the sequences.
- `motion.py` defines the camera path shared by Blender and the screen projection. Change handset motion here and rebuild the device scene to keep the glass and interface aligned.
- `interface.py`, `guest.py` and `operations.py` compose the screens. `optics.py` projects them at 4× working resolution. The social montage uses three instances of the same animated housing with separate interfaces.
- `people.py` pairs each guest with their entry channel and order preference. `branding.py` renders the platform marks.
- `trattoria.py` holds the dishes, descriptions and prices for both printed and digital menus. `card.py` builds and animates the menu.
- `cartons.py` builds the printed packaging. `parcels.py` stages and renders it.
- `graphics.py` supplies letter timings shared with `score.py`. `soundtrack.py` verifies that mixing preserves the picture packets and timestamps. `verify.py` decodes the film, checks both streams and measures registration in the phone shots.

## Rebuild

Run in this folder with Python 3.11, curl, FFmpeg and ffprobe. Dependencies and the original Mixkit recordings require a network connection. Each build command replaces the corresponding Blender file. Save manual changes separately or omit those commands to render from existing scenes.

```sh
python3.11 -m venv .work/env
source .work/env/bin/activate
python -m pip install -r requirements.txt
python interface.py
python product.py build
python product.py render
python card.py build
python card.py render
python parcels.py build
python parcels.py render
python film.py
python soundtrack.py
python verify.py
```

After rendering the geometry, use `python film.py 24 76 195 310 405 466 530 731 839 979 1097 1230 1415 1480` to inspect individual frames. For a new mix use `python soundtrack.py Rosso.mp4` and verify the result. The picture-only export is `.work/Picture-Rosso.mp4`.

For a smaller viewing copy, run the following after exporting the master.

```sh
ffmpeg -i Rosso.mp4 -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p -c:a copy -movflags +faststart Rosso-Playback.mp4
python verify.py Rosso-Playback.mp4
```

## Credits and source assets

The four SVGs come from [Simple Icons 13.21.0](https://github.com/simple-icons/simple-icons/tree/13.21.0). Trademarks belong to their owners. No endorsement is implied. [Photos.md](Photos.md) records the earlier generated food and courier artwork. The portraits and handset are adapted from the studio’s previous film work. DM Sans and [DM Serif Display](https://github.com/google/fonts/tree/main/ofl/dmserifdisplay) are included with their OFL licenses.

Music is [Deep Urban by Eugenio Mininni](https://mixkit.co/free-stock-music/bass/), recut from 124 to 120 BPM. The [sound effects](https://mixkit.co/free-sound-effects/) include kitchen, paper, shutter, typing, notification, bell and motorbike recordings. See the [Mixkit licenses](https://mixkit.co/license/). The raw library files are excluded from the archive. Their downloads are checked against `audio-sources.json`.
