import unittest

from whatsapptest import is_valid_phone_number, normalize_message


class TestWhatsAppScript(unittest.TestCase):
    def test_phone_validation_accepts_e164_style_numbers(self) -> None:
        self.assertTrue(is_valid_phone_number("+14155550123"))
        self.assertTrue(is_valid_phone_number("+918888777666"))

    def test_phone_validation_rejects_invalid_numbers(self) -> None:
        self.assertFalse(is_valid_phone_number("14155550123"))
        self.assertFalse(is_valid_phone_number("+12"))
        self.assertFalse(is_valid_phone_number("+1-415-555-0123"))

    def test_normalize_message_collapses_whitespace(self) -> None:
        self.assertEqual(normalize_message("  hello   world  "), "hello world")

    def test_normalize_message_rejects_blank_input(self) -> None:
        with self.assertRaises(ValueError):
            normalize_message("   ")


if __name__ == "__main__":
    unittest.main()
