
# f = open("Test1.txt","w")
# f.write("Hello everyone\n")
# f.write("hello its dips here")
# f.close()


# f = open("Test1.txt","r")
# print("Name of file:",f.name)
# print("mode:",f.mode)

# l1 =["Python","Java","Da"]
# f = open("ListFile.txt","w")
# f.writelines(l1)
# f.close()

import csv

# f = open("Students.txt","w")
# name = input("Enter name :")
# age = int(input("Enter your age: "))
# marks = int(input("Enter student marks: "))

# f.write(f"Name:{name},Age:{age},Marks:{marks}\n")

# f.close()
# print("Student data saved sucessfully!")



f = open("demo.txt","r")
data = f.read()
print(data)
