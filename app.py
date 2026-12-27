import random

number = random.randint(1, 100)
guess = int(input("Guess the number : "))

if guess == number:
    print("Correct! You won ")
else:
    print(f"Wrong! It was {number}")
