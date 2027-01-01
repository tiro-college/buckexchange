import unittest
from pathlib import Path
from main import replay
from engine import Trade

DEMO = Path(__file__).parent.parent / "examples" / "demo.txt"


def run_demo():
    with open(DEMO) as f:
        return list(replay(f).trades)


class TestDemoFile(unittest.TestCase):
    def test_demo_file_gives_expected_trades(self):
        self.assertEqual(run_demo(), [
            Trade(10, 1, 10100, 5),
            Trade(10, 2, 10100, 3),
        ])

    def test_replaying_twice_gives_same_trades(self):
        self.assertEqual(run_demo(), run_demo())


if __name__ == "__main__":
    unittest.main()