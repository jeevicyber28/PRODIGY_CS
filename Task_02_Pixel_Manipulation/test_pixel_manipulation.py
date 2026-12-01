import os
import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from main import encrypt_image, decrypt_image  # noqa: E402


class TestPixelManipulation(unittest.TestCase):
    def test_rgb_and_rgba_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "sample.png")
            enc = os.path.join(tmp, "enc.png")
            dec = os.path.join(tmp, "dec.png")

            orig = Image.new("RGB", (4, 4), (45, 190, 240))
            orig.putpixel((2, 2), (255, 0, 128))
            orig.save(src)

            encrypt_image(src, 73, output_path=enc)
            decrypt_image(enc, 73, output_path=dec)

            restored = Image.open(dec)
            self.assertEqual(list(restored.getdata()), list(orig.getdata()))


if __name__ == "__main__":
    unittest.main()
