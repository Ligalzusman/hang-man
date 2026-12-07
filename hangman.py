print("hi GIDI")
print("hi")
print("dudu")

import random

print("hiii")


# ===== Settings =====
print("Hello World")

WORDS = [
    "Mango", "banana", "garden", "window", "rocket", "pencil", "guitar",
    "castle", "dragon", "planet", "bridge", "candle", "forest", "island",
    "jacket", "kitten", "laptop", "market", "orange", "pirate", "rabbit",
    "silver", "ticket", "violin", "winter", "yellow", "puzzle", "coffee",
    "github", "python", "large",
]
MAX_WRONG = 6

# The drawing for each number of wrong guesses (0 to 6)
STAGES = [
    """
  +---+
  |   |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
  |   |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
=========""",
]


def show_word(secret, guessed):
    """Return the word with unknown letters as underscores, e.g. 'P _ T H _ N'."""
    return " ".join(letter if letter in guessed else "_" for letter in secret)


def play():
    """Play one round of Hangman."""
    secret = random.choice(WORDS).upper()
    guessed = set()
    wrong = 0

    while True:
        # Show the current state
        print(STAGES[wrong])
        print("\nWord:", show_word(secret, guessed))
        wrong_letters = sorted(l for l in guessed if l not in secret)
        print("Wrong letters:", ", ".join(wrong_letters) or "-")
        print("Tries left:", MAX_WRONG - wrong)

        # Win?
        if all(letter in guessed for letter in secret):
            print(f"\n🎉 You won! The word was {secret}")
            return

        # Lose?
        if wrong >= MAX_WRONG:
            print(f"\n😵 You lost. The word was {secret}")
            return

        # Ask for a letter and check it is valid
        guess = input("\nGuess a letter: ").strip().upper()
        if len(guess) != 1 or not guess.isalpha():
            print("Please type one letter (A-Z).")
            continue
        if guess in guessed:
            print("You already tried that letter.")
            continue

        guessed.add(guess)
        if guess not in secret:
            wrong += 1


def main():
    print("Welcome to Hangman!")
    while True:
        play()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Bye! 👋")
            break


if __name__ == "__main__":
    main()