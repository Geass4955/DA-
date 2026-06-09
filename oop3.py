# Encapsulation 
# The main idea of encapsulation is data handling 
# We can hide the data by adding __ as suffix 
# The hidden data can only be accessed from inside the class 
# Once we leave the class, the hidden data cannot be accessed 
# Even the object of class cannot access the hidden data 

# IF hidden data needs to be accessed,
# We should create a non hidden hidden data inside the class and assign the hidden value to non hidden value 


# class Credentials:
#     def __init__(self, username, password):
#         self.username = username 
#         self.password = password 
#         self.new_password = self.__password
   
# c1 = Credentials("admin","admin123")
# print(c1.username)
# print(c1.__password)    
# print(c1.new_password)   


# Polymorphism 
# Same property different behaviour according to the class 

# +
# print(5 + 10)
# print("5"+"10")


# Decorators 
# Decorators are the special kind of fumction 
# That takes function as an argument 
# The main use of decorators is to modify the recevied function but without changing its orginal code 
# Decorators has a nested function, called wrapper function 
# The Modification of received function takes place inside the wrapper function 
# Decorators returns the wrapped function 
# Staticmethod 
# abstractmethod => We use it at at the time of abstraction 


# staticmethod is uded when we dont need self parameter in our method
