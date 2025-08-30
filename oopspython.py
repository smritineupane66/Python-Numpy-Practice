# OOPS in python 

# OOP stands for Object-Oriented Programming.

# Python is an object-oriented language, allowing 
# you to
# structure your code using classes and objects
# for better organization and reusability

# Python Classes/Objects

# Create a Class
# To create a class, use the keyword class:

# class myclass:   #creating class
#     x=5
# c1 = myclass()  #creating object of class
# print(c1.x)

# Use the __init__() function to assign values to object properties,
# or other operations that are necessary to do when the object is 
# being created:


# class person:
#     def __init__(self,name,age):   #self referes to current object 
#         self.name=name
#         self.age=age

#     def display(self):
#         print(f"hello my name is {self.name} and i am {self.age} years old")    
# p1 = person("smriti",21)
# # print(p1.name)
# # print(p1.age)
# p1.display()


# class Animal:
#     def __init__(self,name,sound):
#         self.name=name
#         self.sound=sound 

#     def make_sound(self):
#         print(f"{self.name} makes {self.sound} sound ")
# a1 = Animal("Dog","Bark")
# a1.make_sound()


# class Animal:
#     def __init__(self,name,sound):
#         self.name=name
#         self.sound=sound 

#     def __str__(self):
#         return f"{self.name} makes {self.sound} sound "
# a = Animal("Dog","Bark")
# # a1.make_sound()
# print(a)


# class Animal:
#     def __init__(self,name,sound):
#         self.name=name
#         self.sound=sound 

#     def make_sound(self):
#        print("sound" + self.sound )
# a = Animal("Dog","Bark")
# a.make_sound()
# # print(a)


# class Person:
#   def __init__(self, name, age):
#     self.name = name
#     self.age = age

#   def myfunc(self):
#     print("Hello my name is " + self.name)

# p1 = Person("John", 36)
# p1.myfunc()


# The self Parameter
# The self parameter is a reference to the current
# instance of the class, and is used to access variables
#  that belong to the class.

# It does not have to be named self, you can call it whatever 
# you like, but it has to be the first parameter of any function
# in the class:

# class person:
#   def __init__(hello,name,age):
#     hello.name = name
#     hello.age = 21

#   def display(hello):
#       print("hello my name is :" + hello.name)

# d1 = person("smriti",21)
# d1.display()

# class person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

#     def __str__(self):
#         return f"{self.name} and {self.age}"
# p1 = person('John', 36)
# print(p1)



# Python Inheritance

# class person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

#     # def __str__(self):
#     def display(self):

#         # return f"{self.name} and {self.age}"
#         print(self.name , self.age)
# p1 = person('John', 36)
# # print(p1)
# p1.display()

# # Create a Child Class
# # To create a class that inherits the functionality from another class,
# #  send the parent class as a parameter when creating the child class:

# # class student(person):
# #     pass   #we use pass when we donot want to add any properties
# # x = student("sita",12)
# # # print(x)
# # x.display()

# # We want to add the __init__() function to the child class 
# # (instead of the pass keyword).

# # class student(person):
# #     def __init__(self, name, age):
# #         person.__init__(self,name, age)
# # Python also has a super() function that will make the child class inherit all the methods and properties from its parent:

# # Example
# class student(person):
#     def __init__(self, name, age,year):
#        super().__init__(name, age)
#        self.year = 2010
# x = student("smriti",21,2010)
# x.display()
# print(x.year)
    #    super use garisakeypaxi parent element lai use garna pardena yeslay
    #    automatically inherit garxa properties parent ko 
    # Add a property called graduationyear to the Student class:

        # overall code is 

# class Employee:
#     def __init__(self,name,salary):
#         self.name=name
#         self.salary= salary
#     def display(self):
#         print("Name:" ,self.name)
#         print("Salary:" ,self.salary)

       
# p1 = Employee("sita",10000)
# p1.display()

# class Manager(Employee):
#     def __init__(self, name, salary,department):
#         super().__init__(name, salary)
#         self.department=department
#     def display(self):
#         super().display()
#         print("Department:",self.department)
# y = Manager("hari",10000,"hr")
# y.display()



class student:
    def __init__(self,name,age):
                 self.name=name
                 self.age = age
                
    def display(self):
        print("Name:" ,self.name)
        print("Salary:" ,self.age)
x1 = student("smriti",21)
x1.display()

class manager(student):
      def __init__(self,name,age,salary):
            super().__init__(name,age)
            self.salary=salary

                
      def display(self):
            super().display()
            print("salary:",self.salary)
     

        


# Python Iterators
# An iterator is an object that can be looped through, one element at a time.

# class MyNumbers:
#   def __iter__(self):
#     self.a = 1
#     return self

#   def __next__(self):
#     x = self.a
#     self.a += 1
#     return x

# myclass = MyNumbers()
# myiter = iter(myclass)

# print(next(myiter))
# print(next(myiter))
# print(next(myiter))
# print(next(myiter))
# print(next(myiter))


# . Polymorphism
# ➤ Definition:
# Polymorphism means same function name behaves
# differently based on the object calling it.

# Polymorphism is often used in Class methods, 
# where we can have multiple classes with the same method name.

# For example, say we have three classes: Car, Boat, and Plane,
# and they all have a method called move():



# class Car:
#     def __init__(self,brand,model):
#         self.brand = brand
#         self.model = model

#     def move(self):
#         print("drive")
# class Boat:
#     def __init__(self,brand,model):
#         self.brand = brand
#         self.model = model

#     def move(self):
#         print("Okay")

# class Plane:
#     def __init__(self,brand,model):
#         self.brand = brand
#         self.model = model

#     def move(self):
#         print("No")
# c1 = Car("ford","mustang")  
# b1 = Boat("sita","gita")
# p1 = Plane("nita","lita")

# for x in (c1,b1,p1):
#   x.move()

#   hamlay polymorphism ma same method vako vayera 3 
# ta class ko aakaichoti execute garna sakxau 
# count = 0
# while count < 5:
#     print(count)
#     count += 1


# Python Scope


# def display():
#     x=100  function 
#     def innerfunc():   #function inside functio
#       print(x)
#     innerfunc()
# display()


# Global variables are available from within any scope, global and local.

# x=100    
# def display():
#  print("inside:",x)   #global can be acess inside or outside both
# display()
# print("outside:",x)  #outside function

# If you use the global keyword, the variable belongs to the global scope:

# x = 100
# def display():
#     global x
#     x=200
#     print("x is:",x)
# display()
# print(x)


# Python Modules

# def display(name):
#     print("hello:",name)

# person1 = {
#   "name": "John",
#   "age": 36,
#   "country": "Norway"
# }

# Re-naming a Module
# You can create an alias when you import a 
# module, by using the as keyword:


# Import From Module
# You can choose to import only parts from
# a module, by using the from keyword.


# def users(name,age,country):
#     print("hello:",name)
#     print('hello age:',age)
#     print("country:",country)




# person1 = {
#   "name": "John",
#   "age": 36,
#   "country": "Norway"
# }
# person2 = {
#   "name": "Johnaaa",
#   "age": 36,
#   "country": "Norway"
# }


# now go to module.py 

# fruits = ["apple","bananan"]
# print(fruits[0])
# fruits.append("mango")
# print(fruits)
# Python Dates
# import datetime
# # now = datetime.datetime.now()   #now date and time
# # today = datetime.date.today() #today date
# # dates = datetime.date(2025,1,2)   #custome date
# d1 = datetime.datetime(2025,7,1)
# d2 = datetime.datetime(2023,2,4)
# d3=d2-d1
# print(d3)

# print("current date and time:",now)
# print("current date :",today)
# print("custom date:",dates)
# print("year:",today.year)
# print("year:",today.month)
# print("year:",today.day)


# import datetime

# x = datetime.datetime(2018, 6, 1)

# print(x.strftime("%B"))



# Python Math

# x = pow(3,4)
# print(x)


# # math module 
# import math
# # x = math.sqrt(36)
# # print(x)
# x =math.ceil(1.2)
# y=math.floor(1.4)
# print(x)
# print(y)
# z = math.pi
# print(z)


# Python JSON

# JSON is a syntax for storing and exchanging data.

# JSON is text, written with JavaScript object notation.


# import json


# if we have json string parse into json.loads() method

# x = '{"name":"smriti","age":21}'

# y = json.loads(x)
# print(y["age"])


# if we have python object then convert into json string by using json.dumps()

# x = {
#     "name":"smriti",
#     "age":21
# }
# y = json.dumps(x)
# print(y)



# import json
# print(json.dumps({"name":"smriti"}))
# print(json.dumps(["apple","mango"]))
# print(json.dumps(("apple","papapa")))
# print(json.dumps(21.3))
# print(json.loads('{"name":"smrit","age":21}'))
# print(json.dumps(True))


# dict = object
# list = array
# tuple = array



# import json

# x = {
#   "name": "John",
#   "age": 30,
#   "married": True,
#   "divorced": False,
#   "children": ("Ann","Billy"),
#   "pets": None,
#   "cars": [
#     {"model": "BMW 230", "mpg": 27.5},
#     {"model": "Ford Edge", "mpg": 24.1}
#   ]
# }

# print(json.dumps(x))

# python object into json string dumps 



# import re
# text = "teh rain in spain"
# x = re.search("^teh",text)
# print(x)

# pip = package installer tool

# NumPy = a package (library) that you install using pip
# import numpy as np
# array = np.array([1,2,3,4])
# print("array",array)


# Error handling
# Since the try block raises an error, the except block will be executed.

# Without the try block, the program will crash and raise an error:

# try:
#     print("hello")
# except:   #if an erro happens in try python jumps here
#     print("wrong")
# else:   #else will only work if no error happens in try
#     print("nothing went wrong")


# try:
#     num = int(input("Enter a number:"))
#     square = num**2
#     print("square of number is :",square)
# except:
#     print("errors")



# try:
#     num1 = int(input("Enter a number:"))
#     num2 = int(input("Enter a second number:"))
#     new_numbers = num1/num2
# except ValueError:
#     print("Invalid number")
# except ZeroDivisionError:
#     print("if second number is zero")
# else:
#     print("divison results:",new_numbers)
# finally:
#     print("Opearion completed")



# try:
#     num=int(input("enter a number:"))
# except ValueError:
#     print("invalid number")
# except ZeroDivisionError:
#     print('cannot divison by zero')
# else:
#     print(f"result")
# finally:
#     print("operation completed:")


# price = float(input("Enter price: "))
# print("Price is", price)


# users = input("enter 3 numbers :")
# news = list(map(int,users.split()))
# total = sum(news)
# print("sum is :",total)




# nums = [1, 2, 3, 4, 5, 6]
# even = list(filter(lambda x: x % 2 == 0, nums))
# print(even)


# for i in range(5):
#     print(i)