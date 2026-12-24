import unittest
from order import Order, Side


class TestOrder(unittest.TestCase):
    def test_valid_order_is_created(self):
        order = Order(1, Side.BUY, 5025, 10)
        self.assertEqual(order.order_id, 1)
        self.assertEqual(order.side, Side.BUY)
        self.assertEqual(order.price_cents, 5025)
        self.assertEqual(order.quantity, 10)

    def test_float_price_is_rejected(self):
        with self.assertRaises(TypeError):
            Order(2, Side.BUY, 50.25, 10)

    def test_string_side_is_rejected(self):
        with self.assertRaises(TypeError):
            Order(4, "Buy", 5999, 10)

    def test_zero_quantity_is_rejected(self):
        with self.assertRaises(ValueError):
            Order(7, Side.SELL, 5025, 0)

    def test_negative_price_is_rejected(self):
        with self.assertRaises(ValueError):
            Order(154, Side.BUY, -100, 10)

    def test_bool_price_is_rejected(self):
        with self.assertRaises(TypeError):
            Order(23, Side.SELL, True, 23)

    def test_bool_quantity_is_rejected(self):
        with self.assertRaises(TypeError):
            Order(8, Side.SELL, 23, True)


if __name__ == "__main__":
    unittest.main()