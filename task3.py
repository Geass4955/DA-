# Register Function
def register():
    username = input("Create username: ")
    password = input("Create password: ")
    return username, password


# Login Function
def login(saved_user, saved_pass):
    while True:
        user = input("Enter username: ")
        password = input("Enter password: ")

        if user == saved_user and password == saved_pass:
            print("Login Successful")
            return True
        else:
            print("Invalid username or password")


# ATM Menu Function
def atm_menu():
    balance = 2300

    while True:
        print(" ATM MENU ")
        print("1. View Balance")
        print("2. Add Balance")
        print("3. Withdraw Balance")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Current Balance =", balance)

        elif choice == "2":
            amount = float(input("Enter amount to add: "))
            balance = balance + amount
            print("Balance Added Successfully")

        elif choice == "3":
            amount = float(input("Enter amount to withdraw: "))

            if amount <= balance:
                balance = balance - amount
                print("Withdraw Successful")
            else:
                print("Insufficient Balance")

        elif choice == "4":
            print("Exiting ATM Menu...")
            break

        else:
            print("Invalid Input")


# Main Program
user, password = register()

if login(user, password):
    atm_menu()