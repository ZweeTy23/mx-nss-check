import unittest

from nss import compute_check_digit, validate_nss


class T(unittest.TestCase):
    def test_roundtrip(self):
        for base in ("1234567890", "0000000000", "9876543210"):
            self.assertTrue(validate_nss(base + compute_check_digit(base))["valid"])

    def test_digito_malo(self):
        good = "1234567890" + compute_check_digit("1234567890")
        bad = good[:-1] + str((int(good[-1]) + 1) % 10)
        self.assertFalse(validate_nss(bad)["valid"])

    def test_formato(self):
        self.assertFalse(validate_nss("123")["valid"])
        self.assertFalse(validate_nss("1234567890A")["valid"])
        self.assertFalse(validate_nss(None)["valid"])

    def test_separadores(self):
        base = "1234567890"
        self.assertTrue(validate_nss(f"{base[:4]}-{base[4:]} {compute_check_digit(base)}")["valid"])


if __name__ == "__main__":
    unittest.main()