# File name
filename = "users.txt"


# Load users from file
def load_users():
    users = []

    try:
        file = open(filename, "r")

        for line in file:
            data = line.strip().split(",")

            user = {
                "username": data[0],
                "password": data[1],
                "balance": float(data[2])
            }

            users.append(user)

        file.close()

    except FileNotFoundError:
        file = open(filename, "w")
        file.close()

    except:
        print("Error loading file")

    return users


# Save users to file
def save_users(users):
    try:
        file = open(filename, "w")

        for user in users:
            line = user["username"] + "," + user["password"] + "," + str(user["balance"]) + "\n"
            file.write(line)

        file.close()

    except:
        print("Error saving file")


# Register
def register(users):
    try:
        username = input("Enter username: ")
        password = input("Enter password: ")

        # Duplicate check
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
        save_users(users)

        print("Registration Successful")

    except:
        print("Registration Error")


# ATM Functions
def atm_func(method, username, users):
    try:
        for user in users:
            if user["username"] == username:

                if method == "view":
                    print("Balance:", user["balance"])

                elif method == "add":
                    amount = float(input("Enter amount: "))

                    user["balance"] = user["balance"] + amount
                    save_users(users)

                    print("Balance Added")
                    print("New Balance:", user["balance"])

                elif method == "withdraw":
                    amount = float(input("Enter amount: "))

                    if amount > user["balance"]:
                        print("Insufficient Balance")
                    else:
                        user["balance"] = user["balance"] - amount
                        save_users(users)

                        print("Withdraw Successful")
                        print("Remaining Balance:", user["balance"])

    except ValueError:
        print("Please enter numbers only")

    except:
        print("ATM Error")


# Login
def login(users):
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
                        atm_func("view", username, users)

                    elif choice == "2":
                        atm_func("add", username, users)

                    elif choice == "3":
                        atm_func("withdraw", username, users)

                    elif choice == "4":
                        print("Logged Out")
                        break

                    else:
                        print("Invalid Choice")

                return

        print("Invalid Username or Password")

    except:
        print("Login Error")


# Main Program
users = load_users()

while True:
    try:
        print("\n1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            register(users)

        elif choice == "2":
            login(users)

        elif choice == "3":
            print("Program Ended")
            break

        else:
            print("Invalid Choice")

    except:
        print("Unexpected Error")