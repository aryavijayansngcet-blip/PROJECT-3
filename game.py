import random

def guess_the_number():
    print("🎯 Welcome to Guess the Number!")
    number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Enter your guess (1–100): "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        attempts += 1

        if guess < number:
            print("Too low! Try again.")
        elif guess > number:
            print("Too high! Try again.")
        else:
            print(f"🎉 Correct! The number was {number}.")
            print(f"You won in {attempts} attempts!")
            break

if __name__ == "__main__":
    guess_the_number()
