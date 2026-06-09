# OOP => Object oriented programming 
# OOP is completely based on classes and objects 

# Class is  a blueprint to create the objects
# The structure to build a object is defined the class

# Objects are the instance of class 
# 
# Multiple objects can be created using a single class
# 
# OOP has 4 important pillars 
#  1. Inheritance 
#  2. Encapsulation 
#  3. Polymorphism 
#  4. Abstraction 

# Attributes => The variables defined inside the class 
# Method => Functions defined inside the class 
# Method always has a self parameter 

# Defining a class 
# Class keyword is used to define a class 
# Syntax to define a class 
# class class_name:
#   properties (attributes or method)

# To create a object from a class 
# obj_name = class_name()

class Students:
    name = "Avinash Yadav"

    def abc(self):
        print(self)
        print(" I am displaying abc")

s1 = Students()

print(s1.name)
s1.abc()
print(s1)
print()
print()
s2 = Students()
print(s2.name)
s2.abc()
print(s2)
print()
print()
s3 = Students()
s3.abc()
print(s3)

# Class Attributes 
# The value of attributes doesnot changes according to the object


# Object Attributes 
# The value of attribute changes according to the object 
# To create the object attribute,
# we need a method to set the values for the attributes 