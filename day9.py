# Exception Handaling 
# Error handling 

# An error is handled by using try except 

# try:
# In try block , we write the code that may arise an error 
# If error came in try block, except block will be executed 
# If error didnot came, try block will be executed

# except:
# code to be executed if error arise in try block 


# General error Handling 
# try:
  #  list1 = [1,2,3,4,5,6,7,8,9]
   # print(list1[1])
# except:
  #  print("List doesnot have the provided index")
try:
    list1 = [1,2,3,4,5,6,7,8,9]
    print(list1[1])
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter a number: "))
    print(num1/num2)
    file = open("aaa.txt","r")
    file.close()


except Exception as e:
    print(f"An error occured: {e}")



# Finally block 
# Finally block is always executed 
# Whether error arises or not 

try:
    list1 = [1,2,3,4,5,6,7,8,9]
    print(list1[1])
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter a number: "))
    print(num1/num2)
    file = open("aaa.txt","r")
    file.close()


except Exception as e:
    print(f"An error occured: {e}")

finally:
    print("This is executed anyways.")   


 












   











