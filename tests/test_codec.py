from contextlib import chdir
from tempfile import TemporaryDirectory
import unittest

import cv2
from examples.sample import generate
from support import load_app


class CodecTests(unittest.TestCase):
    def test_visible_overlay_on_every_decoded_frame(self):
        app = load_app(cv2)
        with TemporaryDirectory() as folder, chdir(folder):
            generate()
            with self.assertRaises(FileExistsError):
                generate()
            app["add_watermark"]("sample.avi", "Sample")
            video = cv2.VideoCapture("watermarked_sample.avi")
            try:
                self.assertTrue(video.isOpened(), "XVID output could not be decoded")
                self.assertAlmostEqual(video.get(cv2.CAP_PROP_FPS), 20, places=1)
                for i in range(20):
                    ok, frame = video.read()
                    self.assertTrue(ok, f"Missing frame {i}")
                    self.assertEqual(frame.shape[:2], (480, 640))
                    # The synthetic input is black throughout the caption area.
                    self.assertGreater((frame[430:, :180, 0] > 150).sum(), 100)
                self.assertFalse(video.read()[0])
            finally:
                video.release()
