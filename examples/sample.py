"""Generate a silent one-second test clip with a moving square."""
from pathlib import Path

import cv2
import numpy as np


def generate():
    path = Path("sample.avi")
    if path.exists():
        raise FileExistsError("Choose a directory without sample.avi")
    writer = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*"MJPG"), 20, (640, 480))
    try:
        if not writer.isOpened():
            raise RuntimeError("MJPG output is unavailable")
        for i in range(20):
            frame = np.zeros((480, 640, 3), dtype=np.uint8)
            x = 20 + i * 30
            frame[180:220, x:x + 40] = (200, 120, 50)
            writer.write(frame)
    finally:
        writer.release()


if __name__ == "__main__":
    generate()
