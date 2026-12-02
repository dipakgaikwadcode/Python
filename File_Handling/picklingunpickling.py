import pickle

class Employee:
    def __init__(self,name,age, salary):
        self.name = name 
        self.age = age
        self.salary = salary


    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("Salary:",self.salary)



n = int(input("Enter how many user data you want !: "))

employees = []

# Accept employee details
for i in range(n):
    print(f"\nEnter details of Employee {i+1}")

    name = input("Enter name: ")
    age = int(input("Enter age: "))
    salary = float(input("Enter salary: "))

    e = Employee(name, age, salary)
    employees.append(e)


# Save employee objects
with open("Emp.txt", "wb") as f:
    pickle.dump(employees, f)

print("\nEmployee data saved successfully!")








# 2.reading obj to a file (unpinkling)


# class Employee:
#     def __init__(self,name,age, salary):
#         self.name = name 
#         self.age = age
#         self.salary = salary


#     def display(self):
#         print("Name:",self.name)
#         print("Age:",self.age)
#         print("Salary:",self.salary)


# f = open("Emp.txt","rb")
# e=pickle.load(f)
# print(e)
# e.display()







# 1.writing object to a file (pinkling)

# class Employee:
#     def __init__(self,name,age, salary):
#         self.name = name 
#         self.age = age
#         self.salary = salary


#     def display(self):
#         print("Name:",self.name)
#         print("Age:",self.age)
#         print("Salary:",self.salary)


# e1 = Employee("Diapk",22,56000)

# f = open("Emp.txt","wb")
# pickle.dump(e1,f)
# f.close()
