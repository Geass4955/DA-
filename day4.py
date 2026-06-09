# Function to register
def register():
    username = input("Create username: ")
    password = input("Create password: ")
    return username, password


# Function to login
def login(saved_user, saved_pass):
    user = input("Enter username: ")
    password = input("Enter password: ")

    if user == saved_user and password == saved_pass:
        print("Login successful")
    else:
        print("Invalid username or password")


# Main program
saved_user = ""
saved_pass = ""

while True:
    print("\n1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        saved_user, saved_pass = register()
        print("Registration successful")

    else:
        if choice == "2":
            login(saved_user, saved_pass)

        else:
            if choice == "3":
                print("Program ended")
                break

            else:
                print("Invalid choice")