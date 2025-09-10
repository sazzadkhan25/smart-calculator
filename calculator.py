print("smart calculator")

history = []

while True:
    print("\nMain Menu")
    print("1. Add")
    print("2. Substract")
    print("3. Multiply")
    print("4. Division")
    print("5. Float Division")
    print("6. Power")
    print("7. Root")
    print("8. Percentage")
    print("9. Show History")
    print("10. Clear History")
    print("11. Exit")

    option = int(input("Choose one option between 1 to 11 : "))

    if option in [1,2,3,4,5,6,7,8]:
        num1 = float(input("Give your first number: "))
        num2 = float(input("Give your second number: "))

        if option == 1:
            result = num1 + num2
            history.append(f"{num1} + {num2} = {result}")
        elif option == 2:
            result = num1 - num2
            history.append(f"{num1} - {num2} = {result}")
        elif option == 3:
            result = num1 * num2
            history.append(f"{num1} * {num2} = {result}")
        elif option == 4:
            result = num1 // num2
            history.append(f"{num1} // {num2} = {result}")
        elif option == 5:
            result = num1 / num2
            history.append(f"{num1} / {num2} = {result}")
        elif option == 6:
            result = num1 ** num2
            history.append(f"{num1} ** {num2} = {result}")
        elif option == 7:
            result = num1 ** (1/num2)
            history.append(f"{num2}-th root of {num1} = {result}")
        elif option == 8:
            result = (num1 / num2) * 100
            history.append(f"{num1} out of {num2} = {result}%")

        print(f"The result of the operation is {result}")

    elif option == 9:
        if history:
            print("\n Calculation History")
            for h in history:
                print(h)
        else:
            print("History is empty.")

    elif option == 10:
        history.clear()
        print("History cleared")

    elif option == 11:
        print("good bye")
        break

    else:
        print("The input is invalid")
