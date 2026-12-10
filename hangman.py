
import random

# List of predefined words
words = ["python", "computer", "developer", "programming", "internet"]

# Select a random word
secret_word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

print("================================")
print("       WELCOME TO HANGMAN")
print("================================")
print("Guess the hidden word one letter at a time!")
print("You have 6 incorrect guesses allowed.\n")

while incorrect_guesses < max_attempts:

    # Display the word with guessed letters
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word)
    print("Incorrect guesses:", incorrect_guesses, "/", max_attempts)

    # Check if the word is completely guessed
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You guessed the word:", secret_word)
        break

    guess = input("\nGuess a letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.\n")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter!\n")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!\n")
    else:
        incorrect_guesses += 1
        print("Wrong guess! Try again.\n")

else:
    print("\nGame Over! You ran out of attempts.")
    print("The correct word was:", secret_word)

print("\nThank you for playing Hangman!")
