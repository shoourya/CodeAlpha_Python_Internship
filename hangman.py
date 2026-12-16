"""CodeAlpha Python Internship - Task 1: Hangman Game"""

import random

WORDS = ["python", "internship", "program", "keyboard", "function"]
MAX_WRONG = 6


def display_word(word, guessed):
    """Return the word with unguessed letters shown as underscores."""
    return " ".join(letter if letter in guessed else "_" for letter in word)


def play():
    word = random.choice(WORDS)
    guessed = []        # all letters guessed so far
    wrong_guesses = 0

    print("=== Welcome to Hangman ===")
    print(f"Guess the word. You can make {MAX_WRONG} wrong guesses.\n")

    while wrong_guesses < MAX_WRONG:
        print("Word:", display_word(word, guessed))
        print("Guessed letters:", " ".join(sorted(guessed)) or "none")
        print(f"Wrong guesses left: {MAX_WRONG - wrong_guesses}")

        guess = input("Enter a letter: ").lower().strip()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.\n")
            continue
        if guess in guessed:
            print("You already guessed that letter.\n")
            continue

        guessed.append(guess)

        if guess in word:
            print("Good guess!\n")
        else:
            wrong_guesses += 1
            print("Wrong guess!\n")

        # Win check
        if all(letter in guessed for letter in word):
            print("Word:", display_word(word, guessed))
            print(f"Congratulations, you won! The word was '{word}'.")
            return

    print(f"Game over! You ran out of guesses. The word was '{word}'.")


def main():
    while True:
        play()
        again = input("\nPlay again? (y/n): ").lower().strip()
        if again != "y":
            print("Thanks for playing!")
            break
        print()


if __name__ == "__main__":
    main()
