# Hangman - simple console game

# - 5 predefined words

# - max 6 incorrect guesses

# - uses random, while, if-else, strings, lists

# Run in Python 3

import random

def pick_word():
    words = ["apple", "banana", "cherry", "mango", "peach"]
    return random.choice(words).lower()

def display_progress(word, guessed_letters):
    return " ".join([ch if ch in guessed_letters else "_" for ch in word])

def hangman():
    word = pick_word()
    guessed_letters = set()
    incorrect_guesses = 0
    max_incorrect = 6
    used_letters = set()

    print("Welcome to Hangman!")
    print(f"You have {max_incorrect} incorrect guesses. Good luck!\n")

    while True:
        progress = display_progress(word, guessed_letters)
        print("Word: ", progress)
        print(f"Incorrect guesses left: {max_incorrect - incorrect_guesses}")
        if used_letters:
            print("Letters used:", " ".join(sorted(used_letters)))
        guess = input("Guess a letter or the full word: ").strip().lower()

        if not guess:
            print("Please enter a letter or word.\n")
            continue

        # Full-word guess
        if len(guess) > 1:
            if guess == word:
                print(f"\nCorrect! The word was '{word}'. You win!")
                break
            else:
                incorrect_guesses += 1
                print(f"'{guess}' is not the word.\n")
        else:
            # Single letter guess
            letter = guess
            if not letter.isalpha():
                print("Please guess alphabetic characters only.\n")
                continue

            if letter in used_letters:
                print(f"You already tried '{letter}'. Try a different letter.\n")
                continue

            used_letters.add(letter)

            if letter in word:
                guessed_letters.add(letter)
                print(f"Good! '{letter}' is in the word.\n")
            else:
                incorrect_guesses += 1
                print(f"Sorry, '{letter}' is not in the word.\n")

        # Win condition: all letters revealed
        if all(ch in guessed_letters for ch in word):
            print(f"Word: {display_progress(word, guessed_letters)}")
            print(f"\nWell done — you found the word '{word}'!")
            break

        # Lose condition
        if incorrect_guesses >= max_incorrect:
            print(f"\nOut of guesses. The word was '{word}'. Better luck next time!")
            break
if __name__== "__main__":
    hangman()
