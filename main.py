import random

import games


def play_guess():
    secret, tries = random.randint(1, 100), 7
    print(f"I picked a number from 1 to 100. You have {tries} tries.")
    while tries > 0:
        try:
            guess = int(input("Guess: "))
        except ValueError:
            print("Enter a whole number.")
            continue
        hint = games.guess_hint(secret, guess)
        if hint == "correct":
            print("Correct, you win!")
            return True
        tries -= 1
        print(f"Go {hint}. Tries left: {tries}")
    print(f"Out of tries. It was {secret}.")
    return False


def play_rps():
    score = {"player": 0, "computer": 0, "draw": 0}
    while max(score["player"], score["computer"]) < 2:
        player = input("rock, paper or scissors: ").strip().lower()
        if player not in games.BEATS:
            print("Not a valid move.")
            continue
        computer = random.choice(list(games.BEATS))
        winner = games.rps_winner(player, computer)
        score[winner] += 1
        print(f"Computer played {computer}. {score['player']}-{score['computer']}")
    won = score["player"] == 2
    print("You win the match!" if won else "The computer wins the match.")
    return won


def play_hangman():
    word, guessed, lives = random.choice(games.WORDS), set(), 6
    while lives > 0:
        print(f"\n{games.mask(word, guessed)}   lives: {lives}   "
              f"wrong: {' '.join(games.wrong_letters(word, guessed)) or '-'}")
        letter = input("Letter: ").strip().lower()
        if len(letter) != 1 or not letter.isalpha() or letter in guessed:
            print("Enter one new letter.")
            continue
        guessed.add(letter)
        if letter not in word:
            lives -= 1
        if games.is_solved(word, guessed):
            print(f"Solved: {word}!")
            return True
    print(f"No lives left. The word was {word}.")
    return False


MENU = {"1": ("Guess the number", play_guess),
        "2": ("Rock paper scissors", play_rps),
        "3": ("Hangman", play_hangman)}


def main():
    wins = played = 0
    while True:
        print()
        for key, (name, _) in MENU.items():
            print(f"{key}) {name}")
        choice = input("Pick a game (q to quit): ").strip()
        if choice == "q":
            print(f"Won {wins} of {played}.")
            break
        if choice not in MENU:
            print("Unknown choice.")
            continue
        played += 1
        if MENU[choice][1]():
            wins += 1


if __name__ == "__main__":
    main()
