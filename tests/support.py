"""Load the prototype without installing or contacting social platforms."""
from pathlib import Path
import runpy
import sys
from unittest.mock import MagicMock, patch


def load_app(cv):
    names = ("requests", "tweepy", "instaloader", "googleapiclient",
             "googleapiclient.discovery", "schedule", "pytube")
    modules = {name: MagicMock(name=name) for name in names}
    modules["cv2"] = cv
    modules["numpy"] = sys.modules.get("numpy", MagicMock())
    with patch.dict(sys.modules, modules):
        return runpy.run_path(str(Path(__file__).resolve().parents[1] / "app.py"))
