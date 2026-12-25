import unittest
from unittest.mock import MagicMock, call

from support import load_app


class EndOfSetup(Exception):
    pass


class ScheduleTests(unittest.TestCase):
    def test_five_local_slots_without_running_jobs(self):
        app = load_app(MagicMock())
        clock = app["schedule"]
        clock.every.assert_not_called()
        clock.run_pending.side_effect = EndOfSetup

        with self.assertRaises(EndOfSetup):
            app["schedule_posts"]()

        daily = clock.every.return_value.day
        self.assertEqual(daily.at.call_args_list, [
            call(slot) for slot in ("09:00", "12:00", "15:00", "18:00", "21:00")
        ])
        jobs = daily.at.return_value.do.call_args_list
        self.assertEqual(len(jobs), 5)
        for job in jobs:
            callback, path = job.args
            self.assertIs(callback, app["upload_video"])
            self.assertIn(path, ("video_1.mp4", "video_2.mp4"))
        app["build"].assert_not_called()
