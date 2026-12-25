from dataclasses import dataclass
from order import Order, Side
from book import OrderBook

@dataclass(frozen=True)
class Trade:
    buy_order_id: int
    sell_order_id: int
    price_cents: int
    quantity: int


class MatchingEngine:
    def __init__(self):
        self.book = OrderBook()      # a fresh, empty order book
        self.trades = []     # history of every trade, oldest first

    def _crosses(self, order: Order) -> bool:
        if order.side == Side.BUY:
            best = self.book.best_ask()
            return best is not None and order.price_cents >= best
        else:
            best = self.book.best_bid()
            return best is not None and order.price_cents <= best

    def submit(self, order: Order) -> list[Trade]:
        new_trades = []

        while order.quantity > 0 and self._crosses(order):
            if order.side == Side.BUY:
                levels = self.book.asks
                best_price = self.book.best_ask()
            else:
                levels = self.book.bids
                best_price = self.book.best_bid()

            line = levels[best_price]
            resting = line[0]

            qty = min(order.quantity, resting.quantity)

            if order.side == Side.BUY:
                buy_id, sell_id = order.order_id, resting.order_id
            else:
                buy_id, sell_id = resting.order_id, order.order_id

            trade = Trade(buy_id, sell_id, resting.price_cents, qty)
            new_trades.append(trade)
            self.trades.append(trade)

            order.quantity -= qty
            resting.quantity -= qty

            if resting.quantity == 0:
                line.popleft()
            if not line:
                del levels[best_price]

        if order.quantity > 0:
            self.book.add(order)

        return new_trades    
    
engine = MatchingEngine()
engine.book.add(Order(1, Side.SELL, 10100, 5))   # Ana
engine.book.add(Order(2, Side.SELL, 10100, 5))   # Ben
engine.book.add(Order(3, Side.SELL, 10200, 10))  # Cy

print(engine.submit(Order(10, Side.BUY, 10100, 8)))

big = Order(11, Side.BUY, 10200, 20)
print(engine.submit(big))
print(engine.book.bids)   # expect a 10200 box holding order 11 with 8 shares
print(engine.book.asks)   # expect {}, since every seller was used up