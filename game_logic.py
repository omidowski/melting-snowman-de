import random
from ascii_art import STAGES

WORDS = ["python", "git", "github", "snowman", "meltdown"]

def get_random_word():
    """Select a random word from the list."""
    return random.choice(WORDS)

def display_game_state(mistakes, secret_word, guessed_letters):
    """Displays the current snowman stage and the word with guessed letters."""
    print(STAGES[mistakes])
    display_word = " ".join(
        [letter if letter in guessed_letters else "_" for letter in secret_word]
    )
    print("Word: " + display_word)
    print("Guessed letters:", " ".join(guessed_letters))
    print("\n" + "-" * 20 + "\n")

def play_game():
    """Main game loop for Snowman Meltdown."""
    secret_word = get_random_word()
    guessed_letters = []
    mistakes = 0
    max_mistakes = len(STAGES) - 1

    print("Welcome to Snowman Meltdown!")

    # ✅ FIX: richtige Gewinnbedingung
    while mistakes < max_mistakes and not set(secret_word).issubset(set(guessed_letters)):
        display_game_state(mistakes, secret_word, guessed_letters)
        guess = input("Guess a letter: ").lower()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabetical character.\n")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try another letter.\n")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print(f"Good guess! '{guess}' is in the word.\n")
        else:
            mistakes += 1
            print(f"Oops! '{guess}' is not in the word.\n")

    # Final state display
    display_game_state(mistakes, secret_word, guessed_letters)

    if set(secret_word).issubset(set(guessed_letters)):
        print("Congratulations! You saved the snowman!\n")
    else:
        print(f"Game over! The word was '{secret_word}'. The snowman melted.\n")

def main():
    """Run the game with replay option."""
    while True:
        play_game()
        replay = input("Do you want to play again? (y/n): ").lower()
        if replay != "y":
            print("Thanks for playing Snowman Meltdown!")
            break