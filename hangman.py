"""Simple Hangman game for beginners.

How to play:
- The game picks a random word.
- You guess one letter at a time.
- You have limited wrong guesses before you lose.
"""

import random
import string


def pick_word() -> str:
    """Return a random word from the list."""
    words = [
        "python",
        "hangman",
        "computer",
        "program",
        "keyboard",
        "mouse",
        "screen",
        "window",
        "variable",
        "function",
    ]
    return random.choice(words)


def display_progress(secret_word: str, guessed_letters: set[str]) -> str:
    """Show the word with underscores for unguessed letters."""
    return " ".join(letter if letter in guessed_letters else "_" for letter in secret_word)


def play_game(max_attempts: int = 7) -> None:
    secret_word = pick_word()
    guessed_letters: set[str] = set()
    wrong_guesses = 0

    print("=" * 40)
    print("WELCOME TO HANGMAN")
    print("=" * 40)
    print(f"I picked a word with {len(secret_word)} letters.")
    print(display_progress(secret_word, guessed_letters))

    while wrong_guesses < max_attempts and set(secret_word) != guessed_letters.intersection(secret_word):
        guess = input("\nGuess a letter: ").lower().strip()

        # Input validation
        if len(guess) != 1 or guess not in string.ascii_lowercase:
            print("Please enter a single letter (a-z).")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct!")
        else:
            wrong_guesses += 1
            print(f"Wrong! Attempts left: {max_attempts - wrong_guesses}")

        print(display_progress(secret_word, guessed_letters))
        print(f"Guessed letters: {' '.join(sorted(guessed_letters))}")

    # End of game result
    if set(secret_word) == guessed_letters.intersection(secret_word):
        print("\n🎉 You guessed the word! Nice work.")
    else:
        print("\n😢 Out of attempts. The word was:", secret_word)


if __name__ == "__main__":
    play_game()
