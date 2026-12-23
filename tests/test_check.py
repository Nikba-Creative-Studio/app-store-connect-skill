import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/app-store-connect/scripts/check.py"


class Checks(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)

    def check(self, status, *args):
        result = subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True)
        self.assertEqual(result.returncode, status, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def listing(self, status, **changes):
        data = json.loads((ROOT / "examples/ro.json").read_text(encoding="utf-8"))
        data.update(changes)
        path = self.folder / "listing.json"
        path.write_text(json.dumps({k: v for k, v in data.items() if v is not None}))
        self.check(status, "metadata", path)

    def test_version(self):
        self.listing(0)
        self.listing(1, release="first")
        self.listing(0, release="first", whats_new=None)
        self.listing(1, whats_new=None)

    def test_unicode(self):
        self.listing(0, keywords="ă"*50, name="ș"*30, review_notes="ț"*2000)
        self.listing(1, keywords="ă"*50+"a")
        self.listing(1, name="ș"*31)
        self.listing(1, review_notes="ț"*2001)

    def test_fields(self):
        self.listing(1, keywords="ok,travel")
        self.listing(1, support_url="contact")
        self.listing(1, description=" ")
        self.listing(1, privacy_url=None)

    def images(self, status):
        self.check(status, "screens", self.folder, "--size", "12x20")

    def test_image_properties(self):
        path = self.folder / "01.png"
        Image.new("RGB", (12, 20)).save(path)
        self.images(0)
        Image.new("RGBA", (12, 20), "white").save(path)
        self.images(1)
        Image.new("RGB", (20, 12)).save(path)
        self.images(1)
        Image.new("RGB", (12, 20)).save(path, format="JPEG")
        self.images(1)
        path.write_bytes(b"invalid")
        self.images(1)

    def test_count(self):
        self.images(1)
        for i in range(10):
            Image.new("RGB", (12, 20)).save(self.folder / f"{i}.jpg")
        self.images(0)
        Image.new("RGB", (12, 20)).save(self.folder / "extra.jpg")
        self.images(1)
