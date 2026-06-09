# Function for arithmetic operations
def calculate(num1, num2, choice):

    if choice == "1":
        print("Addition =", num1 + num2)

    else:
        if choice == "2":
            print("Subtraction =", num1 - num2)

        else:
            if choice == "3":
                print("Multiplication =", num1 * num2)

            else:
                if choice == "4":
                    if num2 != 0:
                        print("Division =", num1 / num2)
                    else:
                        print("Cannot divide by zero")

                else:
                    print("Invalid choice")


# Take input from user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# Loop
while True:
    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "5":
        print("Program ended")
        break

    calculate(num1, num2, choice)