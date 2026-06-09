# sum = lambda a,b:a+b
# print(sum(5,10))

# Syntax
# map(function, group_data_type)

# list1 = [1,2,3,4,5]

# map(lambda x : x*2, list1)
# print(list(map(lambda x : x*2, list1)))

# Filter function 
# Filter function takes a condition and group dat type as an argument
# Filter function filters out the elements from group data type according 
# Syntax 
# filter(function with condition , group data type )

# print(list(filter(lambda x : x>3, list1)))

# Reduce merges the element of group data type into a single value
# Reduce also takes function and group datatype as an argument
# Syntax:
# from functools import reduce 
# reduce (function, group dat type)

# print(reduce(lambda x,y : x+y, list1))

# Zip function 
# Zip combines mutiple group data types into a combined tuple 

# names = ["ujjwal","ram","shyam","hari"]
# age = [25,26,27,29]
# marks = [98,96,56,88,2]
# Syntax 
# zip(group_datatype1 , group_datatype2)

# print(list(zip(names,age,marks)))

# Login and register program by using username and password 
username = []

def operation(method):
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    if method == 'register':
        dict_cred = {username:password}
        usernames.append(dict_cred)
        print("Registration Successfull")
        if method == 'login':
            for cred in usernames:
                if username in cred and cred [username] == password:
                    print("Login Successfull")
                    break
            else:
                 print("Login Failed")

# For else 
# If break encounters in for block , it exists the complete loop 
# Else, else part only is excuted 




while True :
    choice = input("Enter 1 for register, 2 for login, 3 for exist: ")
    if choice == "1":
    operation('register')
    elif choice == "2":
        operation('login')
        elif choice == "3":
            print("Existing")
            break

print("invalid result")            