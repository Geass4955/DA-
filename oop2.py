# Inheritance 
# Inheritance is the process of creating a new class from an existing class.
# The child class can access the properties of parent class

# Types of inheritance 
# 1. Single inheritance 
# One child class inherits from only one parent class 

# class parent:
#     name = "parent class"
#     def display(self):
#      print("I am displaying parent class")
# class child:
#     name = "child class"
#     def display(self):
#         print("I am displaying child class")

# c1 = child()
# print(c1.name)
# c1.display()        

# 2. Multiple inheritance 
# One child class ineritance from multiple parents class 
# MRO order => Method Resolution order 
# The order in which the parent classes are searched when a method is called 
# MRO is always taken from class not from object 
# print(class_name.mro())




# 3. Multilevel inheritance 
# One child class inherites from parent class 
# Then the parent class also inheritance from grandparent class
# SO unltimetely, the child could access the properties of both parents 


# super()
# super() is used to access the properties of parent class from within the child class 
# super() directly calls the method of parent class 

# Constructors 
# Constructors 


