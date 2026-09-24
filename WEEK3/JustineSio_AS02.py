import random

def play_game():
    best_score = float('inf')

    while True:
        print("\n--- New Game ---")

        min_val = int(input("Enter starting number for the range: "))
        max_val = int(input("Enter ending number for the range: "))

        secret = random.randint(min_val, max_val)
        attempts = 0
        max_attempts = 7
        guessed = False

        print(f"\nI am thinking of a number between {min_val} and {max_val}.")
        print(f"You have a maximum of {max_attempts} attempts.")

        while not guessed and attempts < max_attempts:
            guess = int(input(f"Attempt {attempts + 1}/{max_attempts} - Enter your guess: "))
            attempts += 1

            if guess < secret:
                print("Too low!")
            elif guess > secret:
                print("Too high!")
            else:
                print(f"Good Job! You guessed the number in {attempts} attempts!")
                guessed = True

                if attempts < best_score:
                    best_score = attempts

        if not guessed:
            print(f"\nGame Over! The secret number was {secret}.")

        if best_score != float('inf'):
            print(f"--- Current Best Score: {best_score} attempts ---")

        play_again = input("\nPlay again? (y/n): ").strip().lower()
        if play_again != 'y':
            print("Thanks for playing!")
            break

play_game()