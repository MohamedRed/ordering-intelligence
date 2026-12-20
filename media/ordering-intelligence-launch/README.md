# Ordering Intelligence launch film

The 20-second film follows a fictional call for two pizzas through confirmation and pickup. The animated tablet and phone condense the restaurant workflow, including the confirmation sheet, into a few actions. The order states follow `apps/business/lib/features/orders/order_status_helpers.dart`. The customer text comes from `backend/services/notification-service/src/comms_helpers.ts`. No calls, orders or notifications are sent.

## Local rendering

Use a Metal-capable Mac with Helvetica Neue, Command Line Tools, Node with `@napi-rs/canvas` 0.1.100, Python 3 with NumPy, and FFmpeg with VideoToolbox and AAC. Provide the absolute path to a local square pizza photograph in `PHOTO`. The original cut uses the Liive portfolio asset `cafes/assets/images/pizza-n-go/margherita.webp`, which stays outside this repository. The logo comes from the repository's splash vector.

Run these commands from this directory. Each step runs sequentially in a new output directory. The renderer submits one frame at a time and reuses pixel buffers.

```sh
set -eu
test -f "${PHOTO:?Set PHOTO to the Margherita image path}"
export RAYON_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
src="$PWD"
out=$(mktemp -d)
cp ./*.metal "$out/"
cd "$out"
node "$src/atlas.cjs" "$PHOTO"
/usr/bin/clang++ -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" \
  -std=c++17 -O2 -fobjc-arc -framework Foundation -framework AVFoundation \
  -framework Metal -framework CoreVideo -framework CoreMedia \
  -framework CoreGraphics -framework ImageIO "$src/render.mm" -o cinematic
./cinematic still 1280 0.1 3.2 5.5 8.3 12.1 14.8 18.5
nice -n 15 ./cinematic movie 3840 60
python3 -B "$src/score.py" score.wav
ffmpeg -v error -n -threads 1 -filter_threads 1 -i picture.mov -i score.wav \
  -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 256k -af volume=-2.7dB \
  -movflags +faststart -metadata title="Ordering Intelligence" -metadata artist="Liive" \
  Ordering-Intelligence-Launch-4K.mp4
nice -n 15 ffmpeg -v error -n -threads 1 -hwaccel videotoolbox -filter_threads 1 \
  -i Ordering-Intelligence-Launch-4K.mp4 -map 0:v:0 -map 0:a:0 \
  -vf scale=1920:1080:flags=lanczos -c:v h264_videotoolbox -b:v 11500k \
  -pix_fmt yuv420p -tag:v avc1 -c:a copy -movflags +faststart Ordering-Intelligence-Launch.mp4
for film in ./*.mp4; do
  ffprobe -v error -show_entries stream=codec_name,width,height,duration,nb_frames,r_frame_rate "$film"
done
echo "$out"
```

Both H.264 exports should have 1,200 frames at 60 fps with a 20-second stereo audio track. The waveform, reflections, typography and UI are rendered locally. The original score and interaction sounds use synthesized tones and filtered noise.
