"""
Hangman Game
============
A text-based Hangman game where the player guesses a hidden word
one letter at a time. 6 incorrect guesses are allowed.

Concepts used: random, while loop, if-else, strings, lists
"""

import random

# ── 1. Word bank ─────────────────────────────────────────────────────────────
WORDS = ["python", "hangman", "keyboard", "science", "jupiter"]

# ── 2. ASCII art for the gallows (0 = pristine, 6 = full hangman) ────────────
HANGMAN_STAGES = [
    """
       -----
       |   |
           |
           |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
           |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    ========="""
]

# ── 3. Helper functions ───────────────────────────────────────────────────────

def display_state(secret_word, guessed_letters, wrong_count):
    """Print the current gallows, word progress, and wrong guesses."""
    print(HANGMAN_STAGES[wrong_count])
    print()

    # Show correctly guessed letters; hide the rest with underscores
    display_word = " ".join(
        letter if letter in guessed_letters else "_"
        for letter in secret_word
    )
    print(f"  Word: {display_word}")
    print(f"  Wrong guesses left : {6 - wrong_count}")

    wrong_letters = sorted(
        letter for letter in guessed_letters
        if letter not in secret_word
    )
    if wrong_letters:
        print(f"  Incorrect letters  : {', '.join(wrong_letters)}")
    print()


def get_valid_input(guessed_letters):
    """Prompt until the player enters a fresh, single alphabetic character."""
    while True:
        guess = input("  Guess a letter: ").strip().lower()
        if len(guess) != 1:
            print("  ⚠  Please enter exactly one letter.\n")
        elif not guess.isalpha():
            print("  ⚠  Only alphabetic characters are allowed.\n")
        elif guess in guessed_letters:
            print(f"  ⚠  You already guessed '{guess}'. Try another.\n")
        else:
            return guess


def play_round():
    """Run a single game of Hangman. Returns True if the player won."""
    secret_word    = random.choice(WORDS)
    guessed_letters = set()   # all letters guessed so far (right + wrong)
    wrong_count    = 0        # number of incorrect guesses

    print("\n" + "=" * 45)
    print("        🎮  W E L C O M E  T O  H A N G M A N")
    print("=" * 45)
    print(f"  The word has {len(secret_word)} letters. Good luck!\n")

    # ── Main game loop ────────────────────────────────────────────────────────
    while wrong_count < 6:
        display_state(secret_word, guessed_letters, wrong_count)

        # Check win condition
        if all(letter in guessed_letters for letter in secret_word):
            print(f"  🎉  You won! The word was: '{secret_word.upper()}'")
            return True

        guess = get_valid_input(guessed_letters)
        guessed_letters.add(guess)

        if guess in secret_word:
            print(f"\n  ✅  Nice! '{guess}' is in the word.\n")
        else:
            wrong_count += 1
            print(f"\n  ❌  Oops! '{guess}' is not in the word. "
                  f"({6 - wrong_count} chance(s) left)\n")

    # ── Out of guesses ────────────────────────────────────────────────────────
    print(HANGMAN_STAGES[6])
    print(f"\n  💀  Game over! The word was: '{secret_word.upper()}'")
    return False


# ── 4. Main entry point ───────────────────────────────────────────────────────

def main():
    while True:
        play_round()

        print()
        again = input("  Play again? (yes / no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\n  Thanks for playing Hangman! Goodbye 👋\n")
            break


if __name__ == "__main__":
    main()
