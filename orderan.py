foods = []
prices = []
total = 0

while True:
    food = input("Add food (q to quit): ")
    if food.lower() == "q":
        break
    else:
        price = int(input("Enter the price of your order: "))
        foods.append(food)
        prices.append(price)

print("\n----- YOUR CART -----")
print(f"{'Food':<15}{'Price':>10}")
print("-" * 25)

for food, price in zip(foods, prices):
    print(f"{food:<15}{price:>10}")
    total += price

print("-" * 25)
print(f"{'Total:':<15}{total:>10}")
