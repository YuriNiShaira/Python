def show_balance(balance):
    print(f"Your balance is {balance}")

def withdraw(balance):
    print("*" * 20)
    try:
        amount = int(input("Enter amount to withdraw: "))
        if amount > balance:
            print("Insufficient funds.")
            return 0
        elif amount <= 0:
            print("Not a valid amount.")
            return 0
        else:
            return amount
    except ValueError:
        print("Invalid input. Please enter a number.")
        return 0

def deposit():
    print("*" * 20)
    try:
        amount = int(input("Enter amount to deposit: "))
        if amount <= 0:
            print("That's not a valid amount.")
            return 0
        else:
            return amount
    except ValueError:
        print("Invalid input. Please enter a number.")
        return 0

def main():
    print("*" * 20)
    print("Banking Program")
    balance = 0
    is_running = True

    while is_running:
        print("*" * 20)
        print("1. Show balance")
        print("2. Withdraw")
        print("3. Deposit")
        print("4. Exit")
        print("*" * 20)

        choice = input("Enter your choice (1-4): ").strip()
        if choice == '1':
            show_balance(balance)
        elif choice == '2':
            balance -= withdraw(balance)
        elif choice == '3':
            balance += deposit()
        elif choice == '4':
            print("Exiting the program. Thank you!")
            is_running = False
        else:
            print("That's not a valid choice. Please select a number between 1 and 4.")

main()
