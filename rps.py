import random

options = ("rock", "paper", "scissors")
computer = random.choice(options)
player = None
running = True

while running:
    player = input("Rock, Paper or scissors? ")
    print(f"You choose {player}")
    print(f"Computer choose {computer}")

    if player == computer:
        print("Tie")
    elif player == "rock" and computer == "scissors":
        print("You win")
    elif player == "scissors" and computer == "paper":
        print("You win")
    elif player == "paper" and computer == "rock":
        print("You win")
    else:
        print("You lose")

    try_again = input("Try again? y/n ").lower()
    if try_again == "y":
        pass
    elif try_again == "n":
        running = False
    else:
        print("Just answer y or n")
    
    
