import unittest
from pathlib import Path

from amounts import SAMPLE, export_lines


class Amounts(unittest.TestCase):
    def test_sample_matches_golden_file(self):
        expected = (Path(__file__).parent / "golden" / "expected.txt").read_text().splitlines()
        self.assertEqual(export_lines(SAMPLE), expected)


if __name__ == "__main__":
    unittest.main()
