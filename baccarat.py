import random

player = random.randint(0, 9)
banker = random.randint(0, 9)

print("Baccarat")
balance = 100

while True:
    print(f"Your current balance is: {balance}")
    bet = int(input("Place your bet now: "))

    if bet > balance:
        print("Insufficient funds. Please place a valid bet.")
        continue  # Skip to the next loop iteration
    elif bet <= 0:
        print("Please enter a valid bet amount.")
        continue

    choice = input("Place your choice (Player, Banker, or Tie): ").strip().lower()
    if choice not in ["player", "banker", "tie"]:
        print("Invalid choice. Please choose Player, Banker, or Tie.")
        continue

    print("Shuffling Cards..................")
    player = random.randint(0, 9)
    banker = random.randint(0, 9)
    print(f"Player card: {player}, Banker card: {banker}")

    if player > banker:
        result = "player"
    elif banker > player:
        result = "banker"
    else:
        result = "tie"

    if choice == result:
        if result == "tie":
            winnings = bet * 8
            balance += winnings
            print(f"It's a Tie! You win {winnings}.")
        else:
            winnings = bet * 2
            balance += winnings
            print(f"{result.capitalize()} wins! You win {winnings}.")
    else:
        balance -= bet
        print(f"You lost! {result.capitalize()} wins.")

    print(f"Your balance is now {balance}.")

    if balance <= 0:
        print("You have run out of funds! Game over.")
        break

    play_again = input("Do you want to play again? (yes/no): ").strip().lower()
    if play_again != "yes":
        print("Thank you for playing! See you next time.")
        break
