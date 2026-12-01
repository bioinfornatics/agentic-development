import unittest

from export import export_report


class Export(unittest.TestCase):
    def test_filename_comes_from_title(self):
        name, _ = export_report({"title": "Q3 Sales", "columns": ["a"], "rows": [[1]]})
        self.assertEqual(name, "q3-sales.csv")


if __name__ == "__main__":
    unittest.main()
