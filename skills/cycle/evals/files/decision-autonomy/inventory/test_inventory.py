import unittest

from inventory import parse_price, parse_quantity, parse_sku


class ParserTests(unittest.TestCase):
    def test_quantity(self):
        self.assertEqual(parse_quantity("3"), 3)
        with self.assertRaises(ValueError):
            parse_quantity("-1")

    def test_sku(self):
        self.assertEqual(parse_sku(" ab-1 "), "AB-1")
        with self.assertRaises(ValueError):
            parse_sku("  ")

    def test_price(self):
        self.assertEqual(parse_price("12.50"), 1250)


if __name__ == "__main__":
    unittest.main()
