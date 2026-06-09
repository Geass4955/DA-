try:
    # Take input from user
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    # Arithmetic operations
    print("Addition =", num1 + num2)
    print("Subtraction =", num1 - num2)
    print("Multiplication =", num1 * num2)

    # Division operations
    print("Division =", num1 / num2)
    print("Floor Division =", num1 // num2)
    print("Modulus =", num1 % num2)

    # Exponent
    print("Exponent =", num1 ** num2)

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Please enter valid numbers")

except:
    print("Something went wrong")