import unittest

from ledger import balance, calcualte_total


class LedgerTests(unittest.TestCase):
    def test_total(self):
        self.assertEqual(calcualte_total([{"amount": 2}, {"amount": 3}]), 5)

    def test_balance(self):
        self.assertEqual(balance([{"amount": 2}], opening=10), 12)


if __name__ == "__main__":
    unittest.main()
