# Take two numbers from user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# Loop for menu
while True:
    
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Result =", num1 + num2)

    elif choice == "2":
        print("Result =", num1 - num2)

    elif choice == "3":
        print("Result =", num1 * num2)

    elif choice == "4":
        if num2 != 0:
            print("Result =", num1 / num2)
        else:
            print("Cannot divide by zero")

    elif choice == "5":
        print("Program ended")
        break

    else:
        print("Invalid choice")