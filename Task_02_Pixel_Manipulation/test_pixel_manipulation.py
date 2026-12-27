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

            with Image.open(dec) as restored:
                self.assertEqual(list(restored.getdata()), list(orig.getdata()))

    def test_rgba_and_grayscale_roundtrip_and_invalid_key(self):
        with tempfile.TemporaryDirectory() as tmp:
            rgba_src = os.path.join(tmp, "rgba.png")
            rgba_enc = os.path.join(tmp, "rgba_enc.png")
            rgba_dec = os.path.join(tmp, "rgba_dec.png")
            orig_rgba = Image.new("RGBA", (3, 3), (200, 100, 50, 128))
            orig_rgba.save(rgba_src)
            encrypt_image(rgba_src, 99, output_path=rgba_enc)
            decrypt_image(rgba_enc, 99, output_path=rgba_dec)
            with Image.open(rgba_dec) as restored:
                self.assertEqual(list(restored.getdata()), list(orig_rgba.getdata()))

            gray_src = os.path.join(tmp, "gray.png")
            gray_enc = os.path.join(tmp, "gray_enc.png")
            gray_dec = os.path.join(tmp, "gray_dec.png")
            orig_gray = Image.new("L", (3, 3), 240)
            orig_gray.save(gray_src)
            encrypt_image(gray_src, 35, output_path=gray_enc)
            decrypt_image(gray_enc, 35, output_path=gray_dec)
            with Image.open(gray_dec) as restored_gray:
                self.assertEqual(list(restored_gray.getdata()), list(orig_gray.getdata()))

            with self.assertRaises(TypeError):
                encrypt_image(gray_src, True, output_path=gray_enc)

            nested_out = os.path.join(tmp, "nested", "sub", "enc.png")
            saved = encrypt_image(gray_src, 12, output_path=nested_out)
            self.assertEqual(saved, nested_out)
            self.assertTrue(os.path.exists(nested_out))

    def test_rejects_empty_or_in_place_output_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "src.png")
            Image.new("RGB", (2, 2), (10, 20, 30)).save(src)
            with self.assertRaises(ValueError):
                encrypt_image(src, 10, output_path="   ")
            with self.assertRaises(ValueError):
                encrypt_image(src, 10, output_path=src)


if __name__ == "__main__":
    unittest.main()
