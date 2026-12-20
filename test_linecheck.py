import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

class LineCheckTests(unittest.TestCase):
    def test_exit_codes(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.txt"
            for data, expected in [(None, 2), (b"plain\n", 0), (b"windows\r\n", 1)]:
                with self.subTest(data=data):
                    if data is not None:
                        path.write_bytes(data)
                    result = subprocess.run(
                        [sys.executable, str(Path(__file__).with_name("linecheck.py")), str(path)],
                        capture_output=True,
                    )
                    self.assertEqual(result.returncode, expected, result.stderr)
