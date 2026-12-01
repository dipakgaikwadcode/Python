

import os

# print(os.getcwd())

# # 1.create directory

# # os.mkdir("dipak")
# os.mkdir("File_Handling")
# os.makedirs("File_Handling/python")


for dirpath,dirname,filenames in os.walk('.'):
    print(dirpath)
    print(dirname)
    print(filenames)
    print("---------------------------------")





# data = list(reader)
# print(data)
# print("-------------------")
# for row in data:
#     # print(row)
#     for x in row:
#         print(x"",end="")
#         print()



# #3.reading with dictreader obj
# import csv

# f = open("Countries.csv", "r")
# r = csv.DictReader(f)
# print(r)
# print("--------------------------------------")
# for i in r:
#     print(i["Country"],"--------------",[])

# f.close()


# 2.using dictwriter object

# f = open("Countries.csv","w",newline="")
# myfield=["Country","Capital"]
# w = csv.DictWriter(f,fieldnames=myfield)
# w.writeheader()
# w.writerow({'Country':'US','Capital':'Washington'})


# using writer obj

# import csv
# f = open("Employees.csv","w",newline="")
# w = csv.writer(f)
# w.writerow(["Empid","Empname","Salary"])
# w.writerow([101,"dipak",35000])
# w.writerow([102,"shubham",35000])
# f.close()


# import csv

# f = open("Employees.csv", "w", newline="")
# w = csv.writer(f)

# w.writerow(["Empid", "Empname", "Salary"])

# n = int(input("How many employees do you want to enter? "))

# for i in range(n):
#     empid = int(input("Enter Employee ID: "))
#     empname = input("Enter Employee Name: ")
#     salary = int(input("Enter Salary: "))

#     w.writerow([empid, empname, salary])

# f.close()

# print("Employee data saved successfully!")