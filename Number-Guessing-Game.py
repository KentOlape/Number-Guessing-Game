import random

number_to_guess = random.randint(1, 100)
number_of_attempts = 0
max_attempts = 10
print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")
print(f"You have {max_attempts} attempts to guess the number.")
while number_of_attempts < max_attempts:
    guess = input("Make a guess: ")
    if not guess.isdigit():
        print("Please enter a valid number.")
        continue
    guess = int(guess)
    number_of_attempts += 1
    if guess < number_to_guess:
        print("Too low.")
    elif guess > number_to_guess:
        print("Too high.")
    else:
        print(f"Congratulations! You've guessed the number {number_to_guess} in {number_of_attempts} attempts.")
        break



