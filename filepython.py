# create ,read,update,delete files 

# r =read - open file for reading and create if dont exits 
# a - append - opens a file for appending 
# w - write - open a files for writing
# x - create-create return error if file exist

# Python File Open
# f = open("demofile.txt")
# print(f.read())
# f.close()
# You can also use the with statement when opening a file:
# with open("demofile.txt") as f:
#     print(f.read())

    # we can also specify how many characters we want to return 
# with open("demofile.txt") as f:
#     print(f.read(3))
# f.close()

# we can read one line using readline()
# with open ("demofile.txt") as f:
#     print(f.readline())
#     print(f.readline())  #readline line 2 choti call garey 2 choti 2 line aauxa 

# loop gareysi sab file can be read line by line 
# with open ("demofile.txt") as f:
#     for x in f:
#         print(x)


# Python File Write
# a = append = append at end of file 
# w = write will overwrite


# with open("demofile.txt","a") as f:
#     f.write("\nfile has more content\n")

# with open("demofile.txt") as f:
#     print(f.read()) 


# with open("demofile.txt","w") as f:
#     f.write("file has more contentn")

# with open("demofile.txt") as f:
#     print(f.read()) 


# with open ("demofile.txt","a") as f:
#     f.write("\n file has content")
# with open ("demofile.txt") as f:
#     print(f.read())


# overwrite vaneyko purano content erased ani new content aauxa 


# If you want to keep old content and just add 
# new lines, use mode 'a' (append).

# If you want to start fresh and remove old 
# content, use mode 'w' (overwrite).



# with open ("demo.txt","w") as f:
#     f.write("this will overwrite the file")


# with open("demo.txt" ,"a") as f:
#     f.write("\nthis lien is added using append\n")

# with open('demo.txt','r') as f:
#     print(f.read())



# 🗑️ Deleting a File in Python

# import os
# if os.path.exists("demofile.txt"):
#     os.remove("demofile.txt")
# else:
#      print("the file doesnot exis")


# with open("mydata.txt",'r') as f:
#     for x in f:
#       print(x.strip())

# with open("mydata.txt","a") as file:
#    file.write("hi\n")
#    file.write("bi\n")

# count = 0
# with open("mydata.txt","r") as file:
#    for x in file:
#       count+=1
# print("line",count)




# users = input("enter a word: ")

# with open("mydata.txt","r") as f:
#     for line in f:
#         if users.lower() in line.lower():
#             print(line.strip())


# def fibonacci(n):
#     if n<=1:
#         return n
#     else:
#         return fibonacci(n-1) + fibonacci(n-2)
# print(fibonacci(5))
    
         

