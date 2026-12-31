import unittest
from main import replay
from engine import Trade

class TestReplay(unittest.TestCase):
    def test_demo_scenario_produces_expected_trades(self):
        engine = replay([
            "# Ana, Ben and Cy sell",
            "order 1 sell 10100 5",
            "order 2 sell 10100 5",
            "order 3 sell 10200 10",
            "order 10 buy 10100 8",
        ])
        self.assertEqual(engine.trades, [
            Trade(10, 1, 10100, 5),
            Trade(10, 2, 10100, 3),
        ])

    def test_cancelled_order_does_not_trade(self):
        engine = replay([
            "order 1 sell 10100 5",
            "cancel 1",
            "order 10 buy 10100 5",
        ])
        self.assertEqual(engine.trades, [])
        self.assertEqual(engine.book.bids[10100][0].order_id, 10)

    def test_error_names_the_line(self):
        with self.assertRaises(ValueError) as context:
            replay(["order 1 sell 10100 5", "order 2 sell"])
        self.assertIn("line 2", str(context.exception))


if __name__ == "__main__":
    unittest.main()