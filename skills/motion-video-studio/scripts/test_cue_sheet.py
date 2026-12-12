import runpy
import unittest
from pathlib import Path

cues = runpy.run_path(str(Path(__file__).with_name("cue_sheet.py")))["cues"]


class CueTests(unittest.TestCase):
    def test_nested_words(self):
        data = {"segments": [{"words": [{"word": " sí", "start": 0.25, "end": 0.26}, {"word": "3%"}]}]}
        result = cues(30, data)
        self.assertEqual(result["words"], [dict(index=0, text="sí", start=8, end=9)])
        self.assertEqual(result["unaligned"], [dict(index=1, text="3%")])

    def test_one_clock(self):
        data = {"word_segments": [dict(word="Hola", start=1, end=2)]}
        sheet = cues(29.97, data, [2, 1, 1.001])
        self.assertEqual(sheet["beats"], [30, 60])
        self.assertEqual(sheet["words"][0]["start"], sheet["beats"][0])

    def test_invalid_time(self):
        for v in [-1, float("nan"), float("inf")]:
            self.assertRaises(ValueError, cues, v)
            self.assertRaises(ValueError, cues, 30, None, [v])
        self.assertRaises(ValueError, cues, 0)
        self.assertRaises(ValueError, cues, 30, {"word_segments": [dict(word="x", start=1, end=0)]})

    def test_missing_alignment(self):
        self.assertRaises(ValueError, cues, 24, {"segments": [{"text": "hi"}]})


if __name__ == "__main__":
    unittest.main()
