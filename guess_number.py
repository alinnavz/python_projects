import random


number = random.randint(1, 10)
guess = int(input("Guess a number between 1 and 10: "))
while guess != number:
    if guess < number:
        print("More")
    elif guess > number:
        print("Less")
    guess = int(input("Try again: "))
       
print("You win!")