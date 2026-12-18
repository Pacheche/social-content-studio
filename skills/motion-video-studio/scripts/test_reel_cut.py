import runpy
import unittest
from pathlib import Path

timeline = runpy.run_path(str(Path(__file__).with_name("reel_cut.py")))["timeline"]


class Timing(unittest.TestCase):
    def test_construction(self):
        self.assertEqual(list(timeline("construction", [{}] * 4)),
                         [(0, 112), (112, 225), (225, 338), (338, 450)])
        with self.assertRaises(ValueError):
            list(timeline("construction", [{}] * 3))

    def test_voice_boundaries(self):
        shots = [{"end": 1.21}, {"end": 3.7}]
        self.assertEqual(list(timeline("collage", shots)), [(0, 36), (36, 111)])
        for end in (1.21, 1.1, 3.8):
            with self.assertRaises(ValueError):
                list(timeline("collage", [shots[0], {"end": end}]))
        self.assertEqual(list(timeline("stickman", [{"end": 4}])), [(0, 120)])


if __name__ == "__main__":
    unittest.main()
