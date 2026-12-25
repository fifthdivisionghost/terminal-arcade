import unittest
from unittest.mock import patch

import games
import main


class RuleTests(unittest.TestCase):
    def test_guess_hint(self):
        self.assertEqual(games.guess_hint(50, 20), "higher")
        self.assertEqual(games.guess_hint(50, 80), "lower")
        self.assertEqual(games.guess_hint(50, 50), "correct")

    def test_rps(self):
        self.assertEqual(games.rps_winner("rock", "scissors"), "player")
        self.assertEqual(games.rps_winner("rock", "paper"), "computer")
        self.assertEqual(games.rps_winner("rock", "rock"), "draw")

    def test_hangman(self):
        self.assertEqual(games.mask("noon", {"o"}), "_ o o _")
        self.assertFalse(games.is_solved("noon", {"o"}))
        self.assertTrue(games.is_solved("noon", {"o", "n", "x"}))
        self.assertEqual(games.wrong_letters("noon", {"o", "z", "x"}), ["x", "z"])


@patch("builtins.print")
class PlayTests(unittest.TestCase):
    def test_guess_win_and_loss(self, _):
        with patch("random.randint", return_value=42):
            with patch("builtins.input", side_effect=["abc", "10", "42"]):
                self.assertTrue(main.play_guess())
            with patch("builtins.input", side_effect=["1"] * 7):
                self.assertFalse(main.play_guess())

    def test_rps_match(self, _):
        with patch("random.choice", return_value="rock"):
            with patch("builtins.input", side_effect=["lizard", "rock", "paper", "paper"]):
                self.assertTrue(main.play_rps())

    def test_hangman_win_and_loss(self, _):
        with patch("random.choice", return_value="noon"):
            with patch("builtins.input", side_effect=["n", "n", "o"]):
                self.assertTrue(main.play_hangman())
            with patch("builtins.input", side_effect=list("abcdef")):
                self.assertFalse(main.play_hangman())


if __name__ == "__main__":
    unittest.main()
