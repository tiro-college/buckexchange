from order import Order, Side


def parse_line(line: str):
    text = line.strip()
    if not text or text.startswith("#"):
        return None

    words = text.split()
    command = words[0]

    if command == "order":
        if len(words) != 5:
            raise ValueError(f"order needs 5 words, got: {text!r}")
        order_id = int(words[1])
        side = Side(words[2].lower())
        price_cents = int(words[3])
        quantity = int(words[4])
        return ("order", Order(order_id, side, price_cents, quantity))

    if command == "cancel":
        if len(words) != 2:
            raise ValueError(f"cancel needs 2 words, got: {text!r}")
        return ("cancel", int(words[1]))

    raise ValueError(f"unknown command {command!r}") 