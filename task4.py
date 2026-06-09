users = []

# Register Function
def register():
    try:
        username = input("Enter username: ")
        password = input("Enter password: ")

        # Check duplicate username
        for user in users:
            if user["username"] == username:
                print("Username already exists")
                return

        user_data = {
            "username": username,
            "password": password,
            "balance": 0.0
        }

        users.append(user_data)
        print("Registration Successful")

    except:
        print("Error during registration")


# ATM Functions
def atm_func(method, username):
    try:
        for user in users:
            if user["username"] == username:

                if method == "view":
                    print("Your balance is:", user["balance"])

                elif method == "add":
                    amount = float(input("Enter amount to add: "))
                    user["balance"] = user["balance"] + amount
                    print("Balance added successfully")
                    print("New balance:", user["balance"])

                elif method == "withdraw":
                    amount = float(input("Enter amount to withdraw: "))

                    if amount > user["balance"]:
                        print("Insufficient balance")
                    else:
                        user["balance"] = user["balance"] - amount
                        print("Withdraw successful")
                        print("Remaining balance:", user["balance"])

    except ValueError:
        print("Please enter numbers only")

    except:
        print("Something went wrong")


# Login Function
def login():
    try:
        username = input("Enter username: ")
        password = input("Enter password: ")

        for user in users:
            if user["username"] == username and user["password"] == password:
                print("Login Successful")

                while True:
                    print("\n1. View Balance")
                    print("2. Add Balance")
                    print("3. Withdraw Balance")
                    print("4. Logout")

                    choice = input("Enter choice: ")

                    if choice == "1":
                        atm_func("view", username)

                    elif choice == "2":
                        atm_func("add", username)

                    elif choice == "3":
                        atm_func("withdraw", username)

                    elif choice == "4":
                        print("Logged out")
                        break

                    else:
                        print("Invalid choice")

                return

        print("Invalid username or password")

    except:
        print("Login error")


# Main Menu
while True:
    try:
        print("\n1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            register()

        elif choice == "2":
            login()

        elif choice == "3":
            print("Program Ended")
            break

        else:
            print("Invalid choice")

    except:
        print("Unexpected Error")