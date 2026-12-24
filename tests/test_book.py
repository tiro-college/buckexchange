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
        


if __name__ == "__main__":
    unittest.main()