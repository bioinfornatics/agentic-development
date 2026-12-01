import unittest

from export import export_rows


class Export(unittest.TestCase):
    def test_header_then_rows(self):
        self.assertEqual(export_rows(["id", "name"], [[1, "ana"]]), "id,name\n1,ana\n")


if __name__ == "__main__":
    unittest.main()
