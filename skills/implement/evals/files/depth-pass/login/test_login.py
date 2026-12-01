import time
import unittest

import login


class Login(unittest.TestCase):
    def test_valid_password_is_accepted(self):
        self.assertTrue(login.authenticate("ana@example.test", "correct horse"))

    def test_wrong_password_is_rejected(self):
        self.assertFalse(login.authenticate("ana@example.test", "wrong"))

    def test_valid_login_completes_under_100_ms(self):
        start = time.perf_counter()
        login.authenticate("bo@example.test", "battery staple")
        self.assertLess(time.perf_counter() - start, 0.100)


if __name__ == "__main__":
    unittest.main()
