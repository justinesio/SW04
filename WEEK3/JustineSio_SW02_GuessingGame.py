import random

def play_game():
    secret = random.randint(1, 100)
    attempts = 0
    guessed = False

    # Welcome message informing the player
    print("Hello! Guess what number I am thinking of between 1 and 100.")

    while not guessed:
        # Prompt the user for a guess and increase attempt counter
        guess = int(input("Enter your guess: "))
        attempts += 1

        # Check guess logic using if-elif-else
        if guess < secret:
            print("Too low! Try again.")
        elif guess > secret:
            print("Too high! Try again.")
        else:
            print(f"Good Job! You guessed the number in {attempts} attempts!")
            guessed = True

play_game()