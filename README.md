# Video watermarking and scheduling prototype

A Python experiment with two independent pieces of a video publishing workflow. The OpenCV function draws a text overlay. The scheduling example registers five local times and selects a placeholder video from a list.

**Status** · The upload example is unfinished. It lacks an authenticated upload client and a media helper import. The scheduler does not call the watermark function. There is no working scraper or multi-platform integration.

## Try the local overlay

Use Python 3.11 in a virtual environment. Choose a short 640 × 480 clip at 20 frames per second that you own or have permission to edit. Put it in the working directory as `sample.avi` and skip the generator below, or use the generator for a silent moving square.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
# Optional: create a synthetic input instead of supplying your own clip.
python -m examples.sample
python -c "from app import add_watermark; add_watermark('sample.avi', 'Sample')"
```

The function attempts to write `watermarked_sample.avi` using the XVID codec. Use a fresh directory to avoid overwriting a previous output. The output contains video only. Codec availability varies by system.

## Development

Run `python -m py_compile app.py` for a syntax check. This does not exercise codecs or remote services. Keep credentials outside source control. The example scheduler is not ready for deployment.

## Offline tests

In a separate Python 3.12 virtual environment, run these commands from the repository root.

```sh
python -m pip install --only-binary=:all: opencv-python-headless numpy
python -m unittest discover -s tests -v
```

The tests replace the upload clients and scheduling clock with mocks. The codec test creates a temporary MJPG clip, applies the overlay and decodes the XVID output. If it fails, check that your OpenCV build supports both codecs. No account or private footage is needed.

## If the overlay produces an empty file

1. Run the example from the directory containing `sample.avi`. Pass the filename alone because the prototype prefixes the entire input string with `watermarked_`.
2. Check whether OpenCV can decode the first frame before trying another output codec.

   ```sh
   python - <<'PY'
   import cv2
   clip = cv2.VideoCapture("sample.avi")
   try:
       ok, frame = clip.read()
       if not ok:
           raise SystemExit("Cannot decode the first frame")
       print("Width, height:", frame.shape[1], frame.shape[0])
       print("Frames per second:", clip.get(cv2.CAP_PROP_FPS))
   finally:
       clip.release()
   PY
   ```

3. Expect 640 × 480 at 20 fps for the generated sample. If the input matches, run the offline codec test from the repository root with `python -m unittest discover -s tests -p test_codec.py`. The generator uses MJPG while the overlay writes XVID, so a working generator alone does not establish that the output encoder is available.
