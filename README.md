# BuckExchange

BuckExchange is a simulated stock exchange that acts as the middle-man between buyers and sellers, deciding who trades with whom, at what price, and in what order.

![tests](https://github.com/tiro-college/buckexchange/actions/workflows/tests.yml/badge.svg)

## What it does
BuckExchange is a system that allows users to trade with each other by matching bids with the most suitable asks. It uses price to determine who trades with whom, and uses time to decide who gets priority when there is a tie. This is known as price-time priority.

When there is no match, an order is kept in the order book until there is an available match, or until its owner cancels it. If an order only matches partially, the matched shares trade and the remainder stays in the order book. For example, if a bid for 10 shares meets an ask for 5, the bidder gets 5 and the remaining 5 wait in the book.

## Quick start
Requires Python 3.10+. No external libraries.

```
git clone https://github.com/tiro-college/buckexchange.git
cd buckexchange
python main.py examples/demo.txt
```

Output:
```
Trades:
  #10 bought 5 from #1 at $101.00
  #10 bought 3 from #2 at $101.00
Book:
  ask $101.00: 2 shares
```

## Order file format
```
order <id> <buy|sell> <price_cents> <quantity>
cancel <id>
# comments and blank lines are ignored
```
Prices are whole cents, so `10100` means $101.00. Lines starting with `#` and blank lines are ignored.

If a line is invalid, BuckExchange stops and reports the line number, for example `error: line 3: unknown command 'trade'`.

See [`examples/demo.txt`](examples/demo.txt) for a full example.

## How it works
```
order file → parser.py → main.py (replay) → engine.py ↔ book.py → trades
```
- `order.py`: defines a buy or sell order and checks that it is valid, rejecting it if not.
- `book.py`: stores waiting orders by price, finds the best price on each side, and cancels orders.
- `engine.py`: matches new orders against the best available price, using arrival time when prices tie, records the trades, and puts any leftover shares in the book.
- `parser.py`: turns one line of an order file into an action (an order or a cancel).
- `main.py`: runs BuckExchange from the command line, replaying an order file line by line and printing the trades and the final book.

## Design decisions
- **Prices as integer cents:** In Python, `0.1 + 0.2 == 0.3` evaluates to `False`, because floats can't store most decimals exactly. I chose integer cents because they are exact and faster: $101.00 is stored as `10100`.
- **Quantities are whole numbers:** I chose `int` for quantity because it is simple and order execution is direct. Fractional shares could be a future improvement.
- **Arrival order without timestamps:** Orders at the same price wait in a queue. The exchange looks at the order in which they appear and treats the first one as the one that ordered first, since appending puts each new order at the end. Each price level is a `deque`, so removing from the front stays fast however long the queue gets.
- **Trades happen at the resting order's price:** The order that was already waiting set its price first, so it trades at exactly its limit, while the incoming order gets that price or better. For example, a buy at $105 that meets a sell waiting at $101 trades at $101, so the buyer gets a price improvement. Neither side ever trades at a worse price than they asked for, which is the standard rule on real exchanges.
- **Strict validation:** Orders check types before values: a price given as the text `"5025"` should fail with a clear type error, not crash inside a comparison. I used the stricter `type(x) is int` instead of `isinstance`, because in Python `True` counts as an int, so `isinstance` would accept `True` as a price of 1 cent. BuckExchange only accepts plain integers for money and quantities.
- **Empty price levels are removed:** Every price level in the book must hold at least one order. When the last order at a price is filled or cancelled, that price is deleted. Otherwise `best_ask()` or `best_bid()` would still report a price with nobody there, and the engine would try to trade with the front of an empty queue and crash. The engine, cancels and tests all rely on this rule.
- **Bad input stops the replay:** If a line in an order file is invalid, BuckExchange stops and reports the line number rather than skipping it. Skipping could quietly change every trade after it: if a skipped line was a cancel, an order that should have been removed could still trade. Stopping with a clear error and a non-zero exit code means the mistake is noticed and fixed, including by CI.

## Testing
34 tests written with Python's built-in `unittest`, covering order validation, the order book, matching, cancels, the file parser and full replays. GitHub Actions runs them on Python 3.10, 3.12, 3.13 and 3.14 on every push, and also runs the demo file to check the program itself works.

```
python -m unittest discover -s tests
```

Replaying the same file always produces the same trades, and a test checks this by replaying the demo twice and comparing the results.

Some of the bugs the tests caught while I was building it:
- An order with shares left over was added to the book once per trade instead of once at the end. A regression test now makes sure that can't happen again.
- `submit` stopped returning its trades after a refactor. Seven engine tests failed straight away.
- `isinstance(x, int)` accepted `True` as a price of 1 cent, so validation now uses `type(x) is int`.

## Limitations and next steps
BuckExchange is a learning project, not a real trading system. Current limitations:
- Duplicate order IDs are not rejected, so `cancel` removes the first order it finds with that ID.
- `cancel` searches the whole book, so it gets slower as the book grows. An index from order ID to order would fix this.
- Finding the best price checks every price level. A sorted structure or heap would be faster for large books.
- One stock only, limit orders only (no market orders), and everything is kept in memory.

Next steps:
- Trading bots, plus a written experiment on how a market maker performs against informed traders
- Speed benchmarks and optimisations
- Saving trade history to SQLite
- A live web dashboard

