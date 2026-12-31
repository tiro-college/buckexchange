from engine import MatchingEngine
from parser import parse_line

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

