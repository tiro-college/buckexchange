import unittest
from book import OrderBook
from order import Order, Side

class TestOrderBook(unittest.TestCase):
    def test_empty_book_has_no_best_prices(self):
        book = OrderBook()
        self.assertIsNone(book.best_ask())
        self.assertIsNone(book.best_bid())

    def test_best_ask_is_lowest_sell_price(self):
        book = OrderBook()
        book.add(Order(1, Side.SELL, 10100, 5))   
        book.add(Order(2, Side.SELL, 10100, 5))  
        book.add(Order(3, Side.SELL, 10200, 10)) 
        self.assertEqual(book.best_ask(), 10100)

    def test_same_price_orders_keep_arrival_order(self):
        book = OrderBook()
        book.add(Order(1, Side.SELL, 10102, 7))   
        book.add(Order(2, Side.SELL, 10102, 7))   

        line = book.asks[10102]

        self.assertEqual(len(line), 2)
        self.assertEqual(line[0].order_id, 1)
        self.assertEqual(line[1].order_id, 2)

    def test_best_bid_is_highest_buy_price(self):
        book = OrderBook()
        book.add(Order(1, Side.BUY, 10301, 5))   
        book.add(Order(2, Side.BUY, 10305, 5)) 
        book.add(Order(3, Side.SELL, 10400, 10))  
        self.assertEqual(book.best_bid(), 10305)

    def test_cancel_removes_waiting_order(self):
        book = OrderBook()
        book.add(Order(1, Side.SELL, 10100, 5))   
        book.add(Order(2, Side.SELL, 10100, 5)) 

        self.assertTrue(book.cancel(1))
        self.assertEqual(book.asks[10100][0].order_id, 2)
        self.assertEqual(len(book.asks[10100]), 1)

    def test_cancel_keeps_arrival_order(self):
        book = OrderBook()
        book.add(Order(1, Side.SELL, 10100, 5))   
        book.add(Order(2, Side.SELL, 10100, 5))  
        book.add(Order(3, Side.SELL, 10100, 10)) 

        self.assertTrue(book.cancel(2))
        line = book.asks[10100]

        self.assertEqual(line[0].order_id, 1)
        self.assertEqual(line[1].order_id, 3)
        self.assertEqual(len(line), 2)
        


    def test_cancel_last_order_removes_level(self):
        book = OrderBook()
        book.add(Order(1, Side.SELL, 10100, 5))   
        book.add(Order(2, Side.SELL, 10100, 5))  
        book.add(Order(3, Side.SELL, 10200, 10)) 

        book.cancel(3)

        self.assertNotIn(10200, book.asks)
        self.assertIn(10100, book.asks)

    def test_cancel_unknown_id_returns_false(self):
        book = OrderBook()
        book.add(Order(1, Side.SELL, 10100, 5))   
        book.add(Order(2, Side.BUY, 9900, 5))  
        book.add(Order(3, Side.SELL, 10100, 10))

        self.assertFalse(book.cancel(8))
        self.assertEqual(len(book.asks[10100]), 2)
        self.assertIn(9900, book.bids)

    def test_cancel_bid(self):
        book = OrderBook()
        book.add(Order(1, Side.BUY, 10100, 5))

        self.assertTrue(book.cancel(1))
        self.assertEqual(book.bids, {})

if __name__ == "__main__":
    unittest.main()