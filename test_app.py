import unittest
import tempfile
from app import snapshot

class SnapshotTests(unittest.TestCase):
    def test_snapshot(self):
        with tempfile.TemporaryDirectory() as root:
            data = snapshot(root)
            self.assertGreater(float(data["Disk total (GiB)"]), 0)
            self.assertGreaterEqual(float(data["Disk free (GiB)"]), 0)
            self.assertTrue(data["System"])
    def test_invalid_path(self):
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaises(OSError): snapshot(root + "/missing")