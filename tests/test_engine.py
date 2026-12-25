import unittest
from engine import MatchingEngine, Trade
from order import Order, Side

class TestMatchingEngine(unittest.TestCase):
    def setUp(self):
        self.engine = MatchingEngine()
        self.engine.book.add(Order(1, Side.SELL, 10100, 5))   # Ana
        self.engine.book.add(Order(2, Side.SELL, 10100, 5))   # Ben
        self.engine.book.add(Order(3, Side.SELL, 10200, 10))  # Cy

    def test_partial_fill_matches_in_arrival_order(self):
        trades = self.engine.submit(Order(10, Side.BUY, 10100, 8))
        self.assertEqual(trades, [
            Trade(10, 1, 10100, 5),
            Trade(10, 2, 10100, 3),
        ])
        self.assertEqual(self.engine.book.asks[10100][0].quantity, 2 )   # Ben's leftover

    def test_no_match_order_waits_in_book(self):
        trades = self.engine.submit(Order(10, Side.BUY, 10000, 9))

        self.assertEqual(trades, [])
        self.assertEqual(self.engine.trades, [])

        line = self.engine.book.bids[10000]
        self.assertEqual(len(line), 1)
        self.assertEqual(line[0].order_id, 10)

        self.assertEqual(line[0].quantity, 9)
        self.assertEqual(self.engine.book.asks[10100][0].quantity, 5)

    def test_trade_uses_resting_price(self):
        trades = self.engine.submit(Order(10, Side.BUY, 10500, 5))

        self.assertEqual(trades, [
            Trade(10, 1, 10100, 5)
        ])

        self.assertEqual(len(self.engine.book.asks[10100]), 1)
        self.assertEqual(self.engine.book.asks[10100][0].order_id, 2)
        self.assertEqual(self.engine.book.bids, {})

    def test_order_matches_across_price_levels(self):
        trades = self.engine.submit(Order(10, Side.BUY, 10200, 20))

        self.assertEqual(trades, [
            Trade(10, 1, 10100, 5),
            Trade(10, 2, 10100, 5),
            Trade(10, 3, 10200, 10)
        ])

        self.assertEqual(self.engine.book.bids, {})
        self.assertEqual(self.engine.book.asks, {})

    def test_leftover_added_to_book_once(self):
        trades = self.engine.submit(Order(10, Side.BUY, 10200, 25))

        self.assertEqual(trades, [
            Trade(10, 1, 10100, 5),
            Trade(10, 2, 10100, 5),
            Trade(10, 3, 10200, 10)
        ])

        line = self.engine.book.bids[10200]

        self.assertEqual(len(line), 1)
        self.assertEqual(line[0].quantity, 5)
        self.assertEqual(line[0].order_id, 10)
        self.assertEqual(self.engine.book.asks, {})

    def test_sell_matches_against_bids(self):
        self.engine.book.add(Order(20, Side.BUY, 9900, 5))
        trades = self.engine.submit(Order(21, Side.SELL, 9800, 5))

        self.assertEqual(trades, [
            Trade(20, 21, 9900, 5)
        ])

        self.assertEqual(self.engine.book.bids, {})
        self.assertEqual(self.engine.book.asks[10100][0].quantity, 5)

    def test_empty_price_level_is_removed(self):
        trades = self.engine.submit(Order(10, Side.BUY, 10100, 10))

        self.assertEqual(trades, [
            Trade(10, 1, 10100, 5),
            Trade(10, 2, 10100, 5),
        ])

        self.assertNotIn(10100, self.engine.book.asks)
        self.assertNotIn(10100, self.engine.book.bids)
        self.assertEqual(len(self.engine.book.asks), 1)
        self.assertIn(10200, self.engine.book.asks)


















