import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_board", ROOT / "tools" / "validate_board.py")
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


class BoardProfileTests(unittest.TestCase):
    def test_checked_in_board_profile_is_valid(self):
        self.assertEqual(MODULE.validate_board(MODULE.load_board()), [])

    def test_documented_claim_requires_https_source(self):
        board = MODULE.load_board()
        board["components"]["ram"]["source"] = "not-a-url"
        self.assertIn(
            "ram: documented component requires an HTTPS source",
            MODULE.validate_board(board),
        )

    def test_unknown_component_cannot_claim_a_value(self):
        board = MODULE.load_board()
        board["components"]["interrupt_controller"]["value"] = "some guessed controller"
        self.assertIn(
            "interrupt_controller: unknown/planned component must not claim a value",
            MODULE.validate_board(board),
        )

    def test_unknown_status_is_rejected(self):
        board = MODULE.load_board()
        board["components"]["soc"]["status"] = "probably"
        self.assertIn(
            "soc: invalid or missing status",
            MODULE.validate_board(board),
        )


if __name__ == "__main__":
    unittest.main()
