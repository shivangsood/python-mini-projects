"""
Number Guessing Game
The computer picks a number from 1 to 20 and you keep guessing until you get it.
"""
import random

LOW = 1
HIGH = 20


def ask_for_guess():
    """Keep asking until the user types a whole number inside the range."""
    while True:
        text = input(f"Your guess ({LOW}-{HIGH}): ")
        try:
            guess = int(text)  # input() gives text, so convert it first
        except ValueError:
            print("Please type a whole number.")
            continue
        if LOW <= guess <= HIGH:
            return guess
        print(f"Stay between {LOW} and {HIGH}.")


def play():
    secret = random.randint(LOW, HIGH)
    tries = 0
    print(f"I'm thinking of a number between {LOW} and {HIGH}.")
    while True:
        guess = ask_for_guess()
        tries += 1
        if guess > secret:
            print("Too high!")
        elif guess < secret:
            print("Too low!")
        else:
            print(f"Correct! You got it in {tries} tries.")
            return


if __name__ == "__main__":
    try:
        play()
    except (EOFError, KeyboardInterrupt):
        print("\nGame ended.")
