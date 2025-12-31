while True:
    num1 = int(input("Enter a Number"))
    num2 = int(input("Enter a Number"))
    operator = input("enter an operator (Type quit if done)")
    if operator == "quit":
            print("Thank you")
            break

    if operator == "+":
            print(num1 + num2)
    elif operator == "-":
            print(num1 - num2)
    elif operator == "*":
            print(num1 * num2)
    elif operator == "/":
            print(num1 / num2)
    else:
            print("Enter a valid operator")
