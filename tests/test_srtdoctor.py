import unittest
from srtdoctor.core import parse_srt, check, repair, dump_srt

SAMPLE = "1\n00:00:00,000 --> 00:00:01,000\nHola\n\n2\n00:00:00,500 --> 00:00:00,400\nSolapa\n"

class TestSrtDoctor(unittest.TestCase):
    def test_parse(self): self.assertEqual(len(parse_srt(SAMPLE)), 2)
    def test_check_finds_overlap_and_bad_end(self):
        kinds = [k for _, k in check(parse_srt(SAMPLE))]
        self.assertIn("overlap", kinds); self.assertIn("end<=start", kinds)
    def test_repair_removes_overlap(self):
        fixed = repair(parse_srt(SAMPLE))
        self.assertLessEqual(fixed[0]["end"], fixed[1]["start"])
    def test_roundtrip(self):
        cues = parse_srt(SAMPLE); self.assertEqual(len(parse_srt(dump_srt(cues))), 2)
if __name__ == "__main__": unittest.main()
