import argparse
import sys
from engine import MatchingEngine
from parser import parse_line

def format_price(cents: int) -> str:
    return f"${cents // 100}.{cents % 100:02d}"

def replay(lines) -> MatchingEngine:
    engine = MatchingEngine()

    for line_number, line in enumerate(lines, start=1):
        try:
            action = parse_line(line)
        except ValueError as error:
            raise ValueError(f"line {line_number}: {error}") from error

        if action is None:
            continue

        kind, value = action
        if kind == "order":
            engine.submit(value)
        else:
            engine.cancel(value)

    return engine

def main():
    arg_parser = argparse.ArgumentParser(description="Replay an order file through BuckExchange.")
    arg_parser.add_argument("file", help="path to an order file")
    args = arg_parser.parse_args()

    try:
        with open(args.file) as f:
            engine = replay(f)
    except FileNotFoundError:
        print(f"error: file not found: {args.file}", file=sys.stderr)
        sys.exit(1)
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)

    print("Trades:")
    for trade in engine.trades:
        print(f"  #{trade.buy_order_id} bought {trade.quantity} "
              f"from #{trade.sell_order_id} at {format_price(trade.price_cents)}")
    if not engine.trades:
        print("  (none)")

    print("Book:")
    for price in sorted(engine.book.asks):
        shares = sum(order.quantity for order in engine.book.asks[price])
        print(f"  ask {format_price(price)}: {shares} shares")
    for price in sorted(engine.book.bids, reverse=True):
        shares = sum(order.quantity for order in engine.book.bids[price])
        print(f"  bid {format_price(price)}: {shares} shares")
    if not engine.book.asks and not engine.book.bids:
        print("  (none)")
    

if __name__ == "__main__":
    main()

