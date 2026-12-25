"""Rules for three small games. No input or printing happens here."""

BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}
WORDS = ["python", "variable", "function", "dictionary", "compiler", "keyboard"]


def guess_hint(secret, guess):
    if guess == secret:
        return "correct"
    return "higher" if guess < secret else "lower"


def rps_winner(player, computer):
    if player == computer:
        return "draw"
    return "player" if BEATS[player] == computer else "computer"


def mask(word, guessed):
    return " ".join(letter if letter in guessed else "_" for letter in word)


def is_solved(word, guessed):
    return set(word) <= set(guessed)


def wrong_letters(word, guessed):
    return sorted(set(guessed) - set(word))
