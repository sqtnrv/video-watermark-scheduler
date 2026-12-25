import unittest
from unittest.mock import MagicMock

from support import load_app


class OverlayTests(unittest.TestCase):
    def test_each_frame_is_marked_before_writing(self):
        cv = MagicMock()
        app = load_app(cv)
        capture = cv.VideoCapture.return_value
        writer = cv.VideoWriter.return_value
        frames = [object(), object()]
        capture.read.side_effect = [(True, f) for f in frames] + [(False, None)]
        events = []
        cv.putText.side_effect = lambda frame, text, *args: events.append(("draw", frame, text))
        writer.write.side_effect = lambda frame: events.append(("write", frame))

        app["add_watermark"]("demo.avi", "Sample")

        self.assertEqual(events, [event for f in frames for event in
                                  (("draw", f, "Sample"), ("write", f))])
        capture.release.assert_called_once_with()
        writer.release.assert_called_once_with()

    def test_empty_input_never_writes_a_frame(self):
        cv = MagicMock()
        cv.VideoCapture.return_value.read.return_value = (False, None)
        load_app(cv)["add_watermark"]("empty.avi", "Sample")
        cv.VideoWriter.return_value.write.assert_not_called()
        cv.VideoCapture.return_value.release.assert_called_once_with()
        cv.VideoWriter.return_value.release.assert_called_once_with()
