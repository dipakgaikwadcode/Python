

# python program to create a simple calculator

# 3 steps to buid calculator program
# 1.function for operations
# 2.user input
# 3.print result

# step1

def addition(num1, num2):
    return num1 + num2

def subtraction(num1, num2):
    return num1 - num2

def multiplcation(num1, num2):
    return num1 * num2

def division(num1, num2):
    return num1 / num2

def avg(num1, num2):
    return (num1 + num2) / 2

# step2

print(
           "Choose the operation you want to perform:\n"
         "1. addition\n"\
         "2. subtraction\n"\
         "3. multiplcation\n"\
         "4. division\n"\
         "5. avg\n"
         )

select = int(input("choose the operation from 1,2,3,4,5:"))

num1 = int(input("Enter the number one: "))
num2 = int(input("Enter the number two: "))


# Step3

if select == 1:
    print(f"Sum of {num1} + {num2} :",addition(num1,num2))

elif select == 2:
    print(f"Subtraction of {num1} - {num2} :",subtraction(num1,num2))

elif select == 3:
    print(f"multiplcation of {num1} * {num2} :",multiplcation(num1,num2))

elif select == 4:
    print(f"division of {num1} / {num2} :",multiplcation(num1,num2))

elif select == 5:
    print(f"average  :",avg(num1,num2))
else:
    print("Enter valid opetion!")
