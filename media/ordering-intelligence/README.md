# Ordering Intelligence film

A 20-second animated product concept featuring a fictional pickup call, a kitchen ticket, the restaurant inbox and a customer notification. The screens condense the actual interaction, including the status confirmation sheet. The ticket illustrates the order data. The film makes no service calls.

The status transitions follow `apps/business/lib/features/orders/order_status_helpers.dart`. The pickup message comes from `backend/services/notification-service/src/comms_helpers.ts`. The end card reads the existing Liive splash vector from the repository root.

## Render locally

Use macOS with Helvetica Neue and Menlo, Node with `@napi-rs/canvas` 0.1.100 on its module path, Python 3 with NumPy, and FFmpeg with libx264 and AAC. Run from this directory. The renderer streams frames to FFmpeg and uses a single video encoder thread.

```sh
export RAYON_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
out=$(mktemp -d)
python3 score.py "$out/score.wav"
nice -n 15 node render.cjs "$out/score.wav" "$out/Ordering-Intelligence.mp4"
ffprobe -v error -show_entries stream=codec_name,duration,nb_frames,width,height "$out/Ordering-Intelligence.mp4"
echo "$out"
```

Run `node review.cjs 3.3 6.4 9.3 12.8 15.6 18.9` to inspect a contact sheet. Each argument is a timestamp in seconds. The output is a 1920 × 1080 H.264 film at 30 fps with an original synthesized stereo score at 48 kHz.

The renderer and score are independent of the deployed apps. Generated media stays outside version control.
