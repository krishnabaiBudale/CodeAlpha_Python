import random

# 1. List of 5 predefined words
word_list = ["python", "coding", "laptop", "screen", "keyboard"]

# 2. Randomly choose one word from the list
secret_word = random.choice(word_list)

# 3. Set up game variables
guessed_letters = []        # List to store letters the player has guessed
incorrect_guesses = 0       # Counter for wrong guesses
max_guesses = 6             # Limit of 6 incorrect guesses

# Create the display word (e.g., "_ _ _ _ _ _" for "python")
# This uses a list comprehension to replace every letter with an underscore
display_word = ["_"] * len(secret_word)

print("Welcome to Hangman!")
print("You have 6 incorrect guesses allowed.")
print("-------------------------------------")

# 4. Main Game Loop (while loop)
# Keep playing as long as incorrect guesses < 6 AND there are still underscores
while incorrect_guesses < max_guesses and "_" in display_word:
    
    # Show the current state of the word
    print("\nWord: " + " ".join(display_word))
    print(f"Incorrect guesses left: {max_guesses - incorrect_guesses}")
    print(f"Letters guessed so far: {guessed_letters}")
    
    # Get player input and convert to lowercase
    guess = input("Guess a letter: ").lower()
    
    # --- Input Validation (if-else) ---
    if len(guess) != 1 or not guess.isalpha():
        print("Invalid input! Please enter a single letter.")
        continue # Skip the rest of the loop and ask again
    
    if guess in guessed_letters:
        print(f"You already guessed '{guess}'. Try a different letter.")
        continue
        
    # Add the guess to the list of guessed letters
    guessed_letters.append(guess)
    
    # --- Check if the guess is correct or incorrect ---
    if guess in secret_word:
        print(f"Good job! '{guess}' is in the word.")
        # Update the display_word list with the correctly guessed letter
        for index in range(len(secret_word)):
            if secret_word[index] == guess:
                display_word[index] = guess
    else:
        print(f"Sorry, '{guess}' is not in the word.")
        incorrect_guesses += 1 # Increase the incorrect guess counter

# 5. Game Over - Check Win or Loss
print("\n-------------------------------------")
if "_" not in display_word:
    print(f"Congratulations! You guessed the word: {secret_word.upper()}!")
else:
    print("You ran out of guesses! You lose.")
    print(f"The correct word was: {secret_word.upper()}")