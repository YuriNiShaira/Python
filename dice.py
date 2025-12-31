import random

print("Welcome to the Multi-Roll Dice Game!")

while True:
    rolls = input("\nEnter the number of rolls (1-6): ").strip()

    if not rolls.isdigit() or not (1 <= int(rolls) <= 6):
        print("Invalid input! Please enter a number between 1 and 6.")
        continue

    rolls = int(rolls)
    print(f"\nRolling the dice {rolls} times... 🎲")

    for i in range(1, rolls + 1):
        dice_roll = random.randint(1, 6)
        print(f"Roll {i}: {dice_roll}")

    play_again = input("\nRoll again? (y/n): ").strip().lower()
    if play_again != 'y':
        print("Thanks for playing, bro! ✌️")
        break
