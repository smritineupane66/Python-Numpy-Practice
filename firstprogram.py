# print("Hello world")


# python version
# import sys
# print(sys.version)


# Python Indentation
# Indentation refers to the spaces at the 
# beginning of a code line.

# Where in other programming languages the 
# indentation in code is for readability only,
# the indentation in Python is very important.

# Python uses indentation to indicate a block
# of code


# if(4>2):
#  print("five is greater than two")
# print("five is greater than two")


# Python Variables
# In Python, variables are created when you assign a value to it:


# Python has no command for declaring a variable.
# x=5
# print(x)

# x = 'sally'
# x=4
# print(x)


# x = str(2)
# y=float(3)
# print(x)
# print(y)


# x = 'sally'
# y=4
# print(type(x))
# print(type(y))


# x = "Python"
# y = "is"
# z = "awesome"
# print(x, y, z)

# a = 2
# A = 'smriti'
# print(A)
# print(a)


# num1 = input("enter number:")
# num2 = input("enter second number:")
# result= int(num1)+ int(num2)
# print(result)

# result={
#     "name":"smriti",
#     "age":21
# }
# print(f"hello {result['name']} you are {result['age']} years old")


# Python - Variable Names

# myvar = "john"
# # my_var 
# _my_var_="sita"
# print(_my_var_)
# MYVAR = "nita"
# print(MYVAR)


# Python Variables - Assign Multiple Values

# x,y,z = "orange","banana","mango"
# print(x)
# print(y)
# print(z)


# x=y=z = "orange"
# print(x)
# print(y)
# print(z)

fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(x)
print(y)
print(z)


# x = "Python "
# y = "is "
# z = "awesome"
# print(x+ y+ z)

# x = 5
# y = "hari"
# print(x,y)

# Python - Global Variables

# x = "sita"

# def display():
#   print("Python is" , x)


# display()

# x = "hari"
# def mydisplay():
#     global x
#     x = "sita"

# mydisplay()
# print("python is " + x )


# x = 'awesome'
# def myfunc():

#   x = 'fantastic'
# myfunc()
# print('Python is ' + x)
# print(type(x))



# x = 'smriti'
# def display():
#     global x
#     x = "sita"
# display()    
# print("python is:" +x)
# print(type(x))
# display()
# datatypes 
# x = ['apple','banana','mango'] //list
# x=("apple", "banana", "cherry") //tuple
# x =  range(6) //range
# x = {"name":"smriti","age":21}  //dict
# x = {"apple", "banana", "cherry"}  //set
# x = frozenset({'apple','banana','mango'})  //frozenset
# x = True //bool
# x = b"Hello"   //bytes
# x = bytearray(3)
# x = memoryview(bytearray(2))  //used to acess memory of binary data
# x = None
# print(x)
# print(type(x))


# setting datatypes 
# x = str("Hello world")
# x = int(20.21)
# x = list(("apple",'banana','mango'))
# x = dict(name="John", age=36)
# x = set(('apple','banana','mango'))
# print(x)
# print(type(x))



# x,y,z = "Tony Stark" , "51" , "genius"
# print(x)
# print(y)
# print(z)


# x = 1.10
# y = 1.0
# z = -35.59

# print(type(x))
# print(type(y))
# print(type(z))


# x = 35e3
# y = 12E4
# z = -87.7e100

# print(type(x))
# print(type(y))
# print(type(z))

# x = 3+5j
# print(type(x))



# Type Conversion

# user = input("enter your anme:")
# print(user)
# display = str(user)
# print(display)

# user = input("enter your age:")
# display = float(user)
# print(display)


# print(float(2))

# x = 10
# y = 5
# print(x+y)

# first= input("enter your first name")
# second = input("enter second name")
# sum = str(first) + str(second)
# print("sum is :" , sum)
# print(first , second)

# user_name= input("enter username: ")
# age = input("enter age: ")
# print(f"hello {user_name} , you are {age} years old")


# x = 1
# y = 2.4

# # a=float(x)
# # print(a)

# b= complex(x)
# print(b)
# print(type(b))




# import random
# print(random.randrange(1,4))


# a = "sita Gita"
# print(a[1])
# print(a[0])

# let x = 'bababa'
# for x in 'bababa':
#     print(x)



# a = "hey smriti"
# print(len(a))  //length of string
# print('hey' in a)   //check if hey is present in a or not 
# if 'smriti' in a:    //print only if smriti is there in a 
#     print('yes')


# import random

# print(random.randrange(1, 10))


# print("hello smriti 'sita' ")

# string[start:end:step]

# user = 'smriti'
# print(user[0:2])
# print(user[:4]) #from start to 3
# print(user[2:])  #from index 2 to end
# print(user[-2])  #last two characters
# print(user[::-1])   #revers estring
# # print(user[1:5:2])   #from index 1 to 4 by step 2


# text = 'programming'
# print(text[3:7])
# print(text[::-1])
# print(text[2:])
# print(text[1:10:2])
# print(text[::2])


# Python - Modify Strings

# user = "hello world"
# # print(user.upper())   #upper case
# # print(user.lower())   #lower case 
# print(user.strip())    #remove any white space from start or end
# print(user.replace("h","s"))   #replace h with s
# print(user.split(","))   #split 


# Python - String Concatenation

# To concatenate, or combine, two strings you can use the + operator.

# a = "hello"
# b = "bye"
# print(a + ", " + b)



# Python - Format - Strings

# But we can combine strings and numbers by using f-strings
# or the format() method!



# numbers = 2
# if(numbers%2==0):
#     print("number is even")
# else:
#     print("number is odd")

# year = int(input("enter a year:"))

# if(year%4==0):
#     print(f"{year} is leap year")
# else:
#     print("f{year} is not a leap year")

nums = [1,2,3,4]
news = list(filter(lambda x : x%2==0,nums))
print(news)









# To specify a string as an f-string, simply put an f in
# front of the string literal, and add curly brackets {} 
# as placeholders for variables and other operations.



# age = "21"
# name = "smriti,neupane"
# print(name.capitalize())
# print(name.casefold())
# print(name.format())

# print(f" my name is: {name} and age: {age}")



# txt = f"The price is {20 * 59} dollars"
# print(txt)


# txt = "We are the so-called \"Vikings\" from the north\n"
# txt2 = "We are the so-called \"Vikings\" from the north."
# txt3 = "We are the so-called \bfrom the north."


# print(txt,txt2,txt3)


# print(bool("abc"))
# print(bool(0))


# user = "smriti"
# user2 = "smriti"

# if (user==user2):
#     print(f"user is  equal to {user2}")
# else:
#           print(" not equal")





# print(bool("abc"))
# print(bool("sita"))
# print(bool(["apple", "cherry", "banana"]))
# bool(["apple", "cherry", "banana"])
# print(bool)



# class myclass():
#   def __len__(self):
#     return 0

# myobj = myclass()
# print(bool(myobj))


# Functions can Return a Boolean
# You can create functions that returns a Boolean Value:



# def display() :
#     return False


# if display():
#     print(f"user is  equal to user2")
# else:
#           print(" not equal")




# users = "smriti"

# if(users=='sita'):
#     print("not equal")
# elif(users=='gita'):
#      print("no")
# else:
#      print("yes")



# student = ["smriti","21","user"]
# print(student[0])
# student[0]="sita"
# print(student)

# for students in student:
#     print(students)

# i=1
# while i< len(student):
#     print(student[i])
#     i+=1


# Python Operators

# x=3
# y=2

# # print(x/3)
# # x=x**5
# # x = x >> 2
# print(x|y)
# print((6 + 3) - (6 + 3))
# print(5 + 4 - 7 + 3)




# List
# Lists are used to store multiple items in a single variable.
# list allows duplicate also


# lists = ["apple","banana","apple",123,2.0]
# print(lists)
# print(len(lists))
# print(type(lists))
# lists.append("users")
# print(lists)
# lists.insert(1,"mang")
# print(lists)
# lists.remove("apple")
# print(lists)


# negative indexing means start from end 
# -1 refers to the last item, -2 refers to the second last item etc.

# lists = ["apple","banana","apple",123,2.0,11]
# print(lists[-1])
# print(lists[2:5])
# print(lists[:2])
# print(lists[2:])    starts from apple to the end 
# print(lists[-3:-1])
# if "apple" in lists:
#     print("yes")

# else:
#     print("no")


# Python - Change List Items

# lists = ["apple","bananan","mango"]
# lists[0]="kiwi"
# lists[1:2] = ["sita","gita","nita"]   #inserting sita gita in second and third anf removing bananan and adding nita
# print(lists)
# # lists[1:3] = ["sita"]   //changing second and third value by replacing it with sita

# Insert Items
# To insert a new list item, without replacing any of 
# the existing values, we can use the insert() method.

# The insert() method inserts an item at the specified index:


# print(len(lists))
# lists.insert(1,"sita")
# print(lists)
# print(len(lists))


# Python - Add List Items

# lists.append("kiwi")  insert item in last by using append
# print(lists)

# thislist = ["apple", "banana", "cherry"]
# thislist.insert(1, "orange")
# print(thislist)

# To append elements from another list to the current list,
# use the extend() method.
# lists = ["apple","bananan","mango"]
# lists2 = ["kiwi","watermelon"]
# lists.extend(lists2)
# lists.append(lists2)
# print(lists)
# print(lists)

# append ma chai lists ma insert vayera aauxa nested vayera value 
# vani extend ma seprate vayera aauxa comma ma 


# Python - Remove List Items

# The remove() method removes the specified item.
# lists.remove("mango")
# print(lists)

# yedi same item cha vani 2 choti list ma yeslay suruko lai remove garxa

# pop removes specified index 
# lists.pop(0)
# print(lists)  
#  del also removes specified index 


# del lists[0]
# print(lists)


# clear method empty the list 

# lists.clear()
# print(lists)


# Python - Loop Lists


# lists = ["apple","banana","cheery"]
# for list in lists:
#     print(list)
# for i in range(len(lists)):
#     print(lists[i])

# # i=0
# # while i<len(lists):
# #     print(lists)
# #     i=i+1




# 🔹 What is List Comprehension?
# It’s a shorter way to create a new list using a loop
# — all in one line.

# new_list = [expression for item in iterable if condition]

# lists = [{"apple","banana","cheery"} for x in range(3)]
# print(lists)

# numbers  = [1,2,3,4,5,6]
# lists=[x for x in numbers if x%2==0]
# print(lists)

# numbers = [1,2,3,4,5]
# print(numbers)
# numbers.insert(5,6)
# print(numbers)
# del numbers[1]
# print(numbers)
# print(len(numbers))





# words = ["smriti"]
# upper = [x.upper() for x in words if len(x)==6]
# print(upper)

# newlist = [x for x in range(10) if x < 5]
# print(newlist)


# fruits = ['apple', 'banana', 'cherry']
# newlist = [x for x in fruits if x == 'banana']
# newlist=[x for x in fruits if x.startswith('b')]
# print(newlist)


# fruits = ['apple', 'banana', 'cherry', 'kiwi', 'mango']
# newlist = [x for x in fruits if len(x)>5]
# print(newlist)


# fitered = [x for x in fruits if x !="banana"]
# print(fitered)


# uppers = [x.upper() for x in fruits if x.startswith('c')]
# print(uppers)



# Python - Sort Lists
# Sort List Alphanumerically
# List objects have a sort() method that will sort the list
# alphanumerically, ascending, by default:


# lists = ["apple","kanana","bananan"]
# lists.sort()
# print(lists)

# listss = [100,2,40,50]
# listss.sort()
# print(listss)


# To sort descending, use the keyword argument reverse = True:

# lists.sort(reverse=True)
# print(lists)

# thislist = ["banana", "Orange", "Kiwi", "cherry"]
# thislist.reverse()
# print(thislist)

# Python - Copy Lists

# lists = ["apple","kanana","bananan"]
# # newlist = lists.copy()
# # print(newlist)


# # Another way to make a copy is to use the built-in method list().

# # newlist = list(lists)
# # print(newlist)

# # ou can also make a copy of a list by using the : (slice) operator.
# newlist = lists[:]
# print(newlist)



# list1 = ["a", "b", "c"]
# list2 = [1, 2, 3]

# # list3 = list1 + list2
# # print(list3)


# for x in list2:
#     list1.append(x)
# print(list1)

#  What is a Tuple?
# A tuple is a collection of values, just like a list, but:

# ✅ Ordered

# ✅ Allows duplicates


# my_tuple = ("apple", "banana", "cherry",123)   #declaring a tuple
# my_tuples = (("apple", "banana", "cherry",123))    #tuple constructor

# tuples = ("apple",)    #single tuple
# print(my_tuple)
# print(len(my_tuple))    
# print(tuples)
# print(type(my_tuple))    #type tuple

# # Python - Access Tuple Items
# print(my_tuple[1])
# print(my_tuple[-1])
# print(my_tuple[1:3])
# print(my_tuple[:2])
# print(my_tuple[3:])
# thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
# print(thistuple[-4:-1])

# if "apple" in thistuple:
#     print("yes")


    # Python - Update Tuples


# x=("apple","banana","mango")
# y=list(x)   #convert tuples to list
# y[0]="sital"   #change the ist
# x = tuple(y)   #again convert into tuple
# print(x)

# # . Tuple unpacking
# # You can assign tuple values to multiple variables:
# fruits,fruit,fru = x
# print(fruits)
# print(fruit)
# print(fru)



# thistuple = ("apple", "banana", "cherry")
# y = list(thistuple)
# y.append("orange")
# thistuple = tuple(y)
# print(thistuple)


# nestedtuples = [("apple",10),("banana",20)]
# for fruit,quality in nestedtuples:
#     print(f"{fruit}->{quality}")


# Note: When creating a tuple with only one item,
#  remember to include a comma after the item,
#  otherwise it will not be identified as a tuple.

# add tuple to tuple 
# y = ("orange",)
# nestedtuples+=y
# print(nestedtuples)
# nestedtuples = ("apple","banana","mango")
# y = list(nestedtuples)
# y.remove("apple")
# nestedtuples=tuple(y)
# print(nestedtuples)


# Or you can delete the tuple completely:
# nestedtuples = ("apple","banana","mango")
# del nestedtuples
# print(nestedtuples)

# tuples = ("apple","bananan","mango","lit")
# y = list(tuples)
# y[1]="sita"
# tuples = tuple(y)
# print(tuples)
# print(tuples[-1])


# Unpacking a Tuple
# When we create a tuple, we normally assign values to it.
# This is called "packing" a tuple:

# If the number of variables is less than the number of 

# values, you can add an * to the variable name and the
# values will be assigned to the variable as a list:


# fruits = ("apple","banana","mango","kiwi")
# (x,*y,z) = fruits
# print(x)
# print(y)
# print(z)

# Python - Loop Tuples
# for x in fruits:
#     print(x)

# for i in range(len(fruits)):
#     print(fruits[i])


# i=0
# while i<len(fruits):
#     print(fruits[i])
#     i=i+1


# Join Two Tuples
# To join two or more tuples you can use the + operator:

# x = ("apple","banana")
# # y=("kiwi","watermelon")
# # print(x*2)



# que solve 
# student = ("Smriti", 21, "CSIT")
# print(student[1])
# name,age,course = student
# print(name)
# print(age)
# print(course)

# x = list(student)
# x[2] = "BCA"
# student = tuple(x)
# print(student)


# tuples = [2,3,4,5,6,7,8,9,10]
# newtuples = [x for x in tuples if(x%2==0)]
# print(newtuples)


# data = [("apple", 2), ("banana", 5), ("mango", 3)]
# for fruit,price in data:
#     print(f"{fruit}->{price}")




# Python Sets
# A set is:

# ✅ Unordered

# ✅ Unindexed

# ✅ No duplicates allowed

# mysets = {"apple","bananan","kiwi"}
# mysets.add("watermelon")
# print(mysets)
# mysets.remove("apple")
# print(mysets)


# To add items from another set into the current set, use the update() method.

# mysets = {"apple","bananan","kiwi"}
# if "apple" in mysets:
#     print("yes")
# mysets2 = {"watermelon","papaya"}
# mysets.update(mysets2)
# print(mysets)
# print(len(mysets))


# a = {1,2,3}
# b={2,3,4}
# print(a.union(b))
# print(a.intersection(b))
# print(a.difference(b))

# thisset = {"apple", "banana", "cherry", True, 1, 2}

# print(thisset)

# set1 = {1, 2, 3, 4}
# set2 = {3, 4, 5, 6}
# print(set1.union(set2))
# print(set1.intersection(set2))
# print(set1.difference(set2))

# fruits = {"apple", "banana", "cherry"}
# more_fruits = ["orange", "mango", "grapes"]
# fruits.update(more_fruits)   #two update two set
# print(fruits)
# fruits.discard("apple")   #discard apple from set
# print(fruits)
# # fruits.pop()   #it will pop or remove random item
# # print(fruits)

# fruits.clear()   #it will clear and empty all set
# print(fruits)

# for x in fruits:   #loop
#     print(x)

# set3 = fruits.union(more_fruits)   #join two sets
# print(set3)

# When using the | operator, separate the sets with more | operators:

# set1 = {"a", "b", "c"}
# set2 = {1, 2, 3}
# set3 = {"John", "Elena"}
# set4 = {"apple", "bananas", "cherry"}

# myset = set1 | set2 | set3 |set4
# print(myset)



# Join a Set and a Tuple
# The union() method allows you to join a set with other data types, like lists or tuples.

# The result will be a set.


# x = {"a","b","c"}
# y=(1,2,3,4)
# z=x.union(y)
# print(z)

# The update() method inserts all items from one set into another.

# The update() changes the original set, and does not return a new set.


# x = {"a","b","c","1"}
# y={1,2,3,4}
# x.update(y)
# print(x)

# x = {"a","b","c"}
# y={"b","c","d"}
# set3 = x-y
# # print(set3)
# set1 = {"apple", "banana", "cherry","microsoft"}
# set2 = {"google", "microsoft", "apple"}

# set3 = set1.symmetric_difference(set2)
# print(set3)
# set1.difference_update(set2)
# print(set1)
# # print(set2)

# print(set3)


# que to solve 
# set1 = {"apple", "banana", "cherry"}
# set2 = {"banana", "mango", "kiwi"}
# set1.add("orange")
# print(set1)
# set2.remove("mango")
# print(set2)


# set2.remove("banana")
# print(set2)

# common = set1.intersection(set2)
# print(common)

# unique = set1.difference(set2)
# print(unique)

# set1.update(set2)
# print(set1)


# Dictionary
# # Dictionaries are used to store data values in key:value pairs.

# A dictionary is a collection which is ordered*, c
# hangeable and do not allow duplicates.


# dictionaries = {
#     "name":"smriti",
#     "age":10
# }
# dictionaries["name"]="sital"
# print(dictionaries)
# dictionaries["subject"]="science"
# print(dictionaries)
# dictionaries.pop("name")
# print(dictionaries)
# for x in dictionaries:
#     print(x,"->",dictionaries[x])
# print(dictionaries["name"])
# print(dictionaries["age"])
# print(dictionaries["subject"])
# print(len(dictionaries))
# print(type(dictionaries))


# car = {
#     "brand":"ford",
#     "model":"mustang",
#     "year":1964
# }
# car.update({"year":2020})
# print(car)
# print(car.items())
# print(car.get("model"))
# if "year" in car:
#     print("yes")
# car["brand"]="toyta"
# print(car)
# car.clear()
# print(car)

# car.pop("model")
# print(car)

# car.clear()
# print(car)
# for x in car.values():   #to acess values
#     print(x)
# for x in car.keys():  #to acess keys
#     print(x)
# for x,y in car.items():  #to acess both key and value
#     print(x,y)

# Update Dictionary
# The update() method will update the dictionary with the items
#  from the given argument.
# car.update({"year":2020})
# print(car)


# x = {'type' : 'fruit', 'name' : 'apple'}
# for y,z in x.items():
#     print(y,z)



# Python - Copy Dictionaries

# car = {
#     "brand":"ford",
#     "model":"mustang",
#     "year":1964
# }

# mycar = car.copy()
# print(mycar)


# # Another way to make a copy is to use the built-in function dict().

# mycar = dict(car)
# print(mycar)


# Nested Dictionaries
# A dictionary can contain dictionaries, 
# this is called nested dictionaries.


# myfamily = {
#   "child1" : {
#     "name" : "Emil",
#     "year" : 2004
#   },
#   "child2" : {
#     "name" : "Tobias",
#     "year" : 2007
#   },
#   "child3" : {
#     "name" : "Linus",
#     "year" : 2011
#   },
#   "users" : {
#       "child1"
      
#   }
# }

# dictioanries = {
#     "names":"smriti",
#     "ages":21
# }
# dictioanries["subject"]="science"
# print(dictioanries)
# dictioanries.update({"ages":22})
# print(dictioanries)
# for key,value in dictioanries.items():
#     print(f"{key}->{value}")





# que to solve now 
# name= "smriti"
# age = 21
# print(f"My name is  {name} and I am {age} years old.")


# fruits = ["apple","banana","mango"]
# fruits.append("orange")
# print(fruits)
# fruits[1] = "Kiwi"
# print(fruits)


# t = ("CSIT", 4, "Patan")
# course,year,college = t
# print(course)
# print(year)
# print(college)


# a = {"apple", "banana"}
# b = {"banana", "kiwi"}
# a.add("mango")
# print(a)
# x= a.intersection(b)
# print(x)
# b.remove('banana')
# print(b)



# student = {
#   "name": "Smriti",
#   "age": 21,
#   "college": "Patan"
# }
# for x in student.keys():
#     print(x)
# student["age"]=22
# print(student)
# student['course'] = "CSIT"
# print(student)


# lists = [1,2,3,4,5,6,7]
# news = [x for x in lists if (x%2==0)]
# print(news)


# def greet():
#     print("Hello , Smriti")
# greet()


# strings = "python"
# for char in strings:
#     print(char)

# age = 20
# if(age>=18):
#     print("Eligible")
# else :
#     print("Not eligible")


# student = {
#     "name":"smriti",
#     "age":21

# }
# news = student.copy()
# print(news)


# numbers = [1,2,3,4,5]
# i=0
# while i<len<range(numbers):
#     print(numbers)
#     i=i+1


# i=1
# total_sum =0

# while i<=10:
#     total_sum+=i
#     i=i+1

# print('Total = ',total_sum)



# Python Match


# student = "smriti"

# match student:
#     case "sita":
#         print("you choose sita")
#     case "gita":
#         print("you choose gita")
#     case "smriti":
#         print("you choose smriti")


# calculator = "+"
# match calculator:
#     case "+":
#         print(5+3)
#     case "-":
#         print(5-3)
#     case _:    #default value
#         print("invalid")


# Combine Values
# Use the pipe character | as an or operator in the case
# evaluation to check for more than one value match in one case:

# If Statements as Guards
# You can add if statements in the case evaluation
# as an extra condition-check:

# plus = 3
# minus = 2
# match plus:
#     case 1|2|4 if minus==2:
#         print("okay")
#     case 3|2|5|6 if plus==3 and minus == 2:
#         print('no')


# Python While Loops

# i = 1
# while   i < 6:
#   print(i)
#   i += 1


# i=1
# while i<4:
#     print(i)
#     if i==3:
#         break
#     i+=1


# With the continue statement we can stop the current 
# iteration, and continue with the next:

# i = 0
# while i < 6:
#   i += 1
#   if i == 3:
#     continue
#   print(i)


# i = 1
# while i < 6:
#   print(i)
#   i += 1
 
# else:

#   print("i is no longer less than 6")


# Python For Loops

# for x in range(3):
#   print(x)


# fruits = ["apple","bananan","cherry"]
# for x in fruits:
#     if x=="bananan":
#         continue
#     print(x)



# for x in range(6):
#     print(x)


# fruits = ["apple","bananan","cherry"]
# for x in fruits:
#     if x=="bananan":
#         break
#     print(x)


# adj = ["red", "big", "tasty"]
# fruits = ["apple", "banana", "cherry"]

# for x in adj:
#   for y in fruits:
#     print(x, y)


# Python Functions



# def my_function():
#     print("hello")

# my_function()

# fname="smriti"
# lname = "neupane"
# def my_function(fname, lname):
#   print(
# fname
# )
# my_function(fname,lname)



# def my_function(country = "Norway"):
#   print("I am from " + country)

# my_function("Sweden")
# my_function("India")
# my_function()
# my_function("Brazil")



# def display (name):
#     for x in name:
#         print(x)
# name = ["smrit","bishnu"]

# display(name)



# def my_function(country):
#   return("I am from " + country)

# print(my_function("chitwan"))

# def my_function(*, x):
#   print(x)

# my_function(x = 3)


# Recursion
# def tri_recursion(k):
#   if(k > 0):
#     result = k + tri_recursion(k - 1)
#     print(result)
#   else:
#     result = 0
#   return result

# print("Recursion Example Results:")
# tri_recursion(6)


# def factorial(n):
#     if(n==1):
#         return 1
#     else:
#         return n * factorial(n-1)
    
# print(factorial(3))



# def recursion(n):
#     if n==0:
#         return 
#     print(n)
#     recursion(n-1)
# recursion(5)

# def sum(n):
#     if(n==1):
#         return 1
#     else:
#         return n + sum(n-1)
# print(sum(3))


# def fibonacci(n):
#     if n==0:
#         return 0
#     elif n==1:
#         return 1
#     else:
#         return fibonacci(n-1)+fibonacci(n-2)
# print(fibonacci(4))


# Python Lambda
# A lambda function can take any number of arguments,
# but can only have one expression.


# lambda arguments : expression


# x = lambda a,b,c: a+10*b+c
# print(x(5,6,2))


# def display(n):
#     return lambda a,b,c:(a+b+c)*n
# news = display(10)
# print(news(2,3,4))


# even = lambda a:a%2==0
# print(even(0))

# numbers = [1,2,3,4,5]   #lamda with list
# new_numbers = list(map(lambda a : a+ 2,numbers))
# print(new_numbers)



# numbers = {1,2,3,4}
# result = set(map(lambda a:a%2==0,numbers))
# print(result)

# map(...) applies the lambda to each item.
# → It gives: map object → [False, True, False, True]


# set(...) converts it to a set, and since sets only store unique values
# , duplicates are removed:

# Final result:

# {False, True}


# with tuple 

# numbers = (1,2,3,4)
# result = tuple(map(lambda a:a%2==0,numbers))
# print(result)

# with dictionary 

# You can't use map() directly on key-value pairs.
# But you can loop or use dict comprehension.

# students = {"name":"smriti","age":21}
# new_student = {
#     key:value+2 if(isinstance(value,int))
#     else value
#       for key,value in students.items()
# }
# print(new_student)

# Use isinstance() to check if value is an int: if value is int then it add two

# filter()
# nums =[1,2,3,4]
# even = list(filter(lambda x: x % 2 == 0, nums))
# print(even)  



# nums = {1,2,3,4}
# filtered = {x for x in nums if x>3}
# print(filtered)


# students = {
#     "name":"smriti",
#     "age":21
# }
# news = {
#   key:value+2 if(isinstance(value,int))
#     else value
#       for key,value in students.items()
# }
# print(news)


# marks = {
#     "ram": 75, "shyam": 55, "gita": 80, "hari": 45
# }
# news = {
#     key:value for key,value in marks.items()
#     if  value>60

# }
# print(news)

# or we do filter method 
# filtered= dict(filter(lambda item:item[1]>60,marks.items()))
# print(filtered)



# que solve 

# students = {
#     "name":"smriti","age":21,"marks":70},
# {"name": "Shyam", "marks": 35},{"name": "Gita", "marks": 80},
# {"name": "Hari", "marks": 25},
# for key,value in students.items():
#     print(students)

# filtered = {
#     key:value for key,value in students.items()
#     if (isinstance(value,int)) and value>40

# }
# print(filtered)

# def passed(n):
#     count = 0
#     for students in n:
#         if students["marks"]>40:
#             count+=1
#     return count
    
# students = [   {"name": "Smriti", "age": 21, "marks": 70},
#     {"name": "Shyam", "marks": 35},
#     {"name": "Gita", "marks": 80},
#     {"name": "Hari", "marks": 25}]
# print(passed(students))


# def sum(n):
#     sum=0
#     for student in n:
#         sum+=student["marks"]
#     return sum
# print(sum(students))

# total = sum([student["marks"] for student in students])
# print(total)


# lists =list(map(lambda s : s["name"].upper(),students))
# print(lists)


# lists = [student["name"].upper() for student in students ]
# print(lists)

# course = ("CSIT","bba")

# x = list(course)  tuple to list
# x[0] = "BCA"  change list value
# course = tuple(x)   list to tuple
# print(course)


# students = 70

# match students:
#     case x if x>80:
#           print("Topper")
#     case x if 60<=x<=80:
#           print("Average")
#     case x if x<60:
#           print("Need Improvement")
#     case _:
#             print("no")    















