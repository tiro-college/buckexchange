from collections import deque
from order import Order, Side


class OrderBook:
    def __init__(self):
        self.bids = {}   # price_cents -> deque of Orders
        self.asks = {}   # price_cents -> deque of Orders

    def add(self, order: Order) -> None:
        if Side.SELL == order.side:
            levels = self.asks
        else:
            levels = self.bids

        if order.price_cents not in levels:
            levels[order.price_cents] = deque()

        levels[order.price_cents].append(order)

    def best_ask(self):
        # lowest selling price, or None if there are no asks
        if not self.asks:
            return None
        return min(self.asks)

    def best_bid(self):
        # highest buying price, or None if there are no bids
        if not self.bids:
            return None
        return max(self.bids)

    def cancel(self, order_id: int) -> bool:
        for levels in (self.bids, self.asks):
            for price, line in levels.items():
                for order in line:
                    if order.order_id == order_id:
                        line.remove(order)
                        if not line:
                            del levels[price]
                        return True
        return False

