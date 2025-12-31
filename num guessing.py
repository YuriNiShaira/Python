import random

lowest_num = 1
highest_num = 10
answer = random.randint(lowest_num, highest_num)
guesses = 0
limit = 4


print("Number Guessing game")

while True:
    guess = int(input("Enter a guess between 1 - 10 "))
    if guess == answer:
        print("You guess right")
        print(f"The number is {answer}")
        break
    elif guesses == limit:
        print("You have no guesses left, You lose")
        print(f"The number is {answer}")
        break
    elif guess < answer:
        print("Too low")
    elif guess > answer:
        print("Too high")
    else:
        guesses += 1
