import sys
from pathlib import Path
from types import SimpleNamespace
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from keylogger import format_key_event  # noqa: E402


class TestKeyloggerFormatting(unittest.TestCase):
    def test_formats_printable_dead_key_and_special_keys(self):
        printable = SimpleNamespace(char="a")
        self.assertEqual(format_key_event(printable, timestamp="2026-12-19 10:00:00"), "[2026-12-19 10:00:00] Key pressed: a\n")

        dead_key = SimpleNamespace(char=None)
        dead_line = format_key_event(dead_key, timestamp="2026-12-19 10:00:00")
        self.assertIn("Special key pressed:", dead_line)
        self.assertNotIn("Key pressed: None", dead_line)

    def test_neutralizes_newline_and_control_characters(self):
        forged = SimpleNamespace(char="\n[2026] fake")
        line = format_key_event(forged, timestamp="2026-12-27 10:00:00")
        self.assertEqual(line.count("\n"), 1)
        self.assertIn("Special key pressed:", line)

        ctrl_c = SimpleNamespace(char="\x03")
        ctrl_line = format_key_event(ctrl_c, timestamp="2026-12-27 10:00:00")
        self.assertIn("'\\x03'", ctrl_line)


if __name__ == "__main__":
    unittest.main()
