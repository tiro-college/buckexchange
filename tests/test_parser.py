import unittest
from parser import parse_line
from order import Order, Side

class TestParseLine(unittest.TestCase):
    def test_order_line_becomes_order_action(self):
        result = parse_line("order 1 sell 10100 5")

        self.assertEqual(result, ("order", Order(1, Side.SELL, 10100, 5)))

    def test_cancel_line_becomes_cancel_action(self):
        result = parse_line("cancel 3")

        self.assertEqual(result, ("cancel", 3))

    def test_comment_and_blank_lines_are_skipped(self):
        self.assertIsNone(parse_line(""))
        self.assertIsNone(parse_line("      "))
        self.assertIsNone(parse_line("#Test case"))

    def test_short_order_line_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_line("order 1 buy")

    def test_unknown_command_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_line("trade 1 sell")

    def test_bad_side_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_line("order 1 hold 10100 5")

if __name__ == "__main__":
    unittest.main()

