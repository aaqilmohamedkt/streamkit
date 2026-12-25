import io
import json
import unittest
from contextlib import redirect_stdout

from streamkit.cli import main
from streamkit.presets import recommend_portrait_preset


class PortraitPresetTests(unittest.TestCase):
    def test_720x1280(self):
        preset = recommend_portrait_preset(1280, 30)
        self.assertEqual((preset.width, preset.height), (720, 1280))
        self.assertLess(preset.width, preset.height)

    def test_1080x1920_60(self):
        preset = recommend_portrait_preset(1920, 60)
        self.assertEqual((preset.width, preset.height, preset.fps), (1080, 1920, 60))

    def test_oversized_falls_back_to_largest(self):
        preset = recommend_portrait_preset(3840, 120)
        self.assertEqual((preset.width, preset.height), (1080, 1920))

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            recommend_portrait_preset(0, 30)

    def test_cli_portrait_flag(self):
        out = io.StringIO()
        with redirect_stdout(out):
            code = main(["presets", "1920", "30", "--portrait"])
        self.assertEqual(code, 0)
        data = json.loads(out.getvalue())
        self.assertEqual((data["width"], data["height"]), (1080, 1920))


if __name__ == "__main__":
    unittest.main()
