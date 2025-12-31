menu = {"popcorn": 60,
        "soda": 30,
        "fries": 20,
        "chips": 20,
        "nachos": 50}

cart = []
total = 0

print("--------- MENU ---------")
for keys , values in menu.items():
    print(f"{keys:10} {values} Pesos")
print("-------------------------")

while True:
    food = input("Select a Food in the menu (q to quit): ").lower()
    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)

for food in cart:
    total += menu.get(food)

print(cart)
print(f"Your total is {total}")
