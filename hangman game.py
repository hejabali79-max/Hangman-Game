
import random

# 1. List of five predefined words
words = ["python", "computer", "developer", "program", "science"]

# 2. Select a random word
secret_word = random.choice(words)

# 3. Game variables
guessed_letters = []
incorrect_guesses = 0
max_attempts = 6

print("=" * 40)
print("       WELCOME TO HANGMAN GAME")
print("=" * 40)

print("\nGuess the hidden word one letter at a time!")
print("You have 6 incorrect guesses allowed.")

# 4. Main game loop
while incorrect_guesses < max_attempts:

    # Display the current word
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Incorrect guesses:", incorrect_guesses)
    print("Remaining attempts:", max_attempts - incorrect_guesses)

    # 5. Check whether the player has won
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You guessed the word!")
        print("The word was:", secret_word)
        break

    # 6. Take input from player
    guess = input("\nEnter a letter: ").lower()

    # 7. Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter!")
        continue

    # 8. Check repeated guesses
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    # 9. Check the guessed letter
    if guess in secret_word:
        print("Correct guess! Great job!")
    else:
        incorrect_guesses += 1
        print("Wrong guess! Try again.")

# 10. Game over condition
else:
    print("\n" + "=" * 40)
    print("             GAME OVER!")
    print("=" * 40)
    print("The correct word was:", secret_word)

print("\nThanks for playing Hangman!")
