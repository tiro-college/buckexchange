from dataclasses import dataclass
from enum import Enum


class Side(Enum):
    BUY = "buy"
    SELL = "sell"


@dataclass
class Order:
    order_id: int
    side: Side
    price_cents: int
    quantity: int

    def __post_init__(self):
        if not isinstance(self.side, Side):
            raise TypeError(f"side must be Side.BUY or Side.SELL, got {self.side!r}")
        
        if not isinstance(self.price_cents, int):
            raise TypeError(f"The price should be an integer, as price is evaluated in cents, got {self.price_cents!r}")
        if self.price_cents <= 0 :
            raise ValueError(f"The price should be a positive integer, got {self.price_cents!r}")

        if not isinstance(self.quantity, int):
            raise TypeError(f"Quantity must be an integer, got {self.quantity!r}")
        if self.quantity <= 0:
            raise ValueError(f"Quantity must be a positive integer, got {self.quantity!r}")

        if not isinstance(self.side, Side):
            raise TypeError(f"side must be Side.BUY or Side.SELL, got {self.side!r}")

        if not type(self.quantity) is int:
            raise TypeError(f"The quantity should be an integer, got {self.quantity!r}")
        
        if not type(self.price_cents) is int:
            raise TypeError(f"The price should be an integer, got {self.price_cents!r}")



