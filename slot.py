import random

def spin_row():
    symbols = ['🍋','🍒','🔔','⭐','🥭']
    return [random.choice(symbols) for i in range(3)]

def print_row(row):
    print("***************")
    print(" | " .join(row))
    print("***************")

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == "🍋":
            return bet * 5
        elif row[0] == "🍒":
            return bet * 5
        elif row[0] == "🔔":
            return bet * 10
        elif row[0] == "⭐":
            return bet * 15
        elif row[0] == "🥭":
            return bet * 20
        elif row[0] == "🍋":
            return bet * 1
        elif row[0] == "🍒":
            return bet * 3
        elif row[0] == "🔔":
            return bet * 5
        elif row[0] == "⭐":
            return bet * 7
        elif row[0] == "🥭":
            return bet * 10
        
    return 0

def main():
    balance = 100
    print("****************************")
    print("Welcome to slot machine")
    print("Symbols: 🍋 🍒 🔔 ⭐ 🥭")
    print("****************************")

    while balance > 0:
        print(f"Current balance: {balance}")

        bet = input("Place bet now: ")

        if not bet.isdigit():
            print("Enter a number")
            continue

        bet = int(bet)

        if bet > balance:
            print("insufficient fund")
            continue
        if bet <= 0:
            print("Bet need more than 0: ") 
            continue
        balance -= bet

        row = spin_row()
        print("Spinning..........\n")
        print_row(row)

        payout = get_payout(row , bet)


        if payout > 0:
            print(f"You won {payout}")
        else:
            print(("Sorry you lost this round"))

        balance += payout

        again = input("Do you want to play again? y/n: ").lower()
        if again != "y":
            break
    print(f"Game over Your final balance is {balance}")

if __name__ == '__main__': 
    main()