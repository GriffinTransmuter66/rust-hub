import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from rust_hub.presets import PRESETS, names


class PresetTests(unittest.TestCase):
    def test_names(self):
        self.assertEqual(names(), ['Auto Loot', 'ESP', 'Recoil Notes'])

    def test_notes_are_text(self):
        for note in PRESETS.values():
            self.assertIsInstance(note, str)
            self.assertTrue(note.strip())


if __name__ == "__main__":
    unittest.main()
# 6uk2-2a66
