"""Integration tests use synthetic pages. Their widths identify their positions."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from pypdf import PdfReader, PdfWriter


class DuplexTest(unittest.TestCase):
    def exercise(self, count, odd, even, reverse=False, encrypted=False):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp, "打印.pdf")
            output = Path(tmp, "打印-duplex")
            w = PdfWriter()
            for page in range(1, count + 1):
                w.add_blank_page(100 + page, 200)
            if encrypted:
                w.encrypt("test password")
            w.write(source)
            cmd = [sys.executable, str(Path(__file__).with_name("duplex.py")), str(source)]
            if reverse:
                cmd.append("--reverse-even")
            run = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
            if encrypted:
                self.assertNotEqual(run.returncode, 0)
                self.assertFalse(output.exists())
                return
            self.assertEqual(run.returncode, 0, run.stderr)
            for name, widths in [("01-odd.pdf", odd), ("02-even.pdf", even)]:
                path = output / name
                if widths is None:
                    self.assertFalse(path.exists())
                else:
                    self.assertEqual([int(p.mediabox.width) for p in PdfReader(path).pages], widths)
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)

    def test_four_pages(self):
        self.exercise(4, [101, 103], [102, 104])

    def test_three_pages_padded(self):
        self.exercise(3, [101, 103], [102, 103])

    def test_reverse_includes_blank(self):
        self.exercise(5, [101, 103, 105], [105, 104, 102], reverse=True)

    def test_one_page(self):
        self.exercise(1, [101], None)

    def test_encrypted_rejected(self):
        self.exercise(2, None, None, encrypted=True)
