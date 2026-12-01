#3.constructors with parameter in parent and child

# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

#     def persondetails(self):
#         print("name:",self.name)
#         print("age:",self.age)

# class Employee(Person):
#     def __init__(self,empid,salary,name,age):
#         super().__init__(name,age)
#         self.empid=empid
#         self.salary=salary

#     def empdetails(self):
#         print("empid:",self.empid)
#         self.persondetails()
#         print("salary:",self.salary)

# e1=Employee(101,45000,"Tom",45)
# e1.empdetails()


#2.If both constructor given then only child constructor is been called
#so to call parents constructor we use super()  in child constructor

# class Parent:
#     def __init__(self):
#         self.a=10
#         print("parents constructor")
#
#     def m2(self):
#         print("parents m2")
#
# class Child(Parent):
#    def __init__(self):
#        super().__init__()
#        self.b=20
#        print("child constructor")
#
#    def m1(self):
#        print("sum=",self.a+self.b)
#
# c1=Child()
# c1.m1()
# c1.m2()


#1.
# class Parent:
#     a=10
#     def __init__(self):
#         print("parents constructor")
#
#     def instmthd(self):
#         print("parents instmthd")
#
#     @classmethod
#     def clsmethd(cls):
#         print("parents clsmethd")
#
#     @staticmethod
#     def stsmthd():
#         print("parents stsmthd")
#
# class Child(Parent):
#     pass
#
# c1=Child()
# print("a=",Child.a)
# print("a=",c1.a)
# print("__________________________")
# c1.instmthd()
# print("______________________")
# c1.clsmethd()
# Child.clsmethd()
# print("_______________________")
# c1.stsmthd()
# Child.stsmthd()


# Employee Management System


# class Employee:
#     def __init__(self,emp_id,name,salary):
#         self.emp_id = emp_id
#         self.name = name
#         self.salary = salary

#     def display_employee(self):
#         print("employee id:",self.emp_id)
#         print("employee name:",self.name)
#         print("salary:",self.salary)
        
# class Manager(Employee):
#     def __init__(self, emp_id, name, salary,department):
#         super().__init__(emp_id, name, salary)
#         self.department = department


#     def display_manager(self):
#         self.display_employee()
       

# e1 = Manager(101,"dips gaikwad",45000,"IT")
# e1.display_manager()



# class Bank:
#     def __init__(self,bank_name,branch):
#         self.bank_name = bank_name
#         self.branch = branch

#     def display_bank(self):
#         print("Bank name:",self.bank_name)
#         print("Branch:",self.branch)

# class Account(Bank):
#     def __init__(self, bank_name, branch,acount_number,balance):
#         super().__init__(bank_name, branch)
#         self.acount_number =acount_number
#         self.balance = balance


#     def display_acount(self):
#         print("Acount number:",self.acount_number)
#         print("Balance:",self.balance)
#         self.balance = self.balance

# class SavingsAccount(Account):
#     def __init__(self, bank_name, branch, acount_number, balance,interest_rate):
#         super().__init__(bank_name, branch, acount_number, balance)
#         self.interest_rate = interest_rate

#     def calculate_interest(self):
#             self.interest = (self.balance * self.interest_rate) / 100

#     def display_savings(self):
#         self.calculate_interest()
#         print("Interst rate:",self.interest_rate)
#         print("Calculated Interst:",self.interest)
#         self.display_acount()

# v1 = SavingsAccount("SBI","belgaon",12345678,100000,5)
# v1.display_savings()