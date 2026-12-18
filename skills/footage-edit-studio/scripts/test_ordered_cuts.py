import runpy
import unittest
from pathlib import Path

ranges = runpy.run_path(str(Path(__file__).with_name("ordered_cuts.py")))["ranges"]


class Cuts(unittest.TestCase):
    def test_reorder(self):
        self.assertEqual(list(ranges(["2:3", "0:1.5"], 3)), [(2, 3), (0, 1.5)])

    def test_invalid(self):
        for item in ("-1:1", "0:4", "1:1", "2:1", "nan:1", "1"):
            with self.assertRaises(ValueError):
                list(ranges([item], 3))


if __name__ == "__main__":
    unittest.main()
