# #3.Accessing in childs static method
# # class A:
# #     @classmethod
# #     def m2(cls):
# #         print("parent class - class method")
# #
# #     @staticmethod
# #     def m3():
# #         print("parent class static method")
# #
# # class C(A):
# #     @staticmethod
# #     def m1():
# #         super(C,C).m2()
# #         super(C,C).m3()
# #
# # c=C()
# # c.m1()

# #2.Accessing properties of parent in childs class method
# class Parent():
#     a=10
#     def __init__(self):
#         self.b=20

#     def m1(self):
#         print("Parent instance  method")

#     @classmethod
#     def m2(cls):
#         print("parent class Class Method")

#     @staticmethod
#     def m3():
#         print("parent class Static Method")

# class Child(Parent):
#     a=80
#     def __init__(self):
#         self.b=100

#     @classmethod
#     def clsmthd(cls):
#         print("a=",super().a)
#         #super().__init__() -error
#         #super().m1()--error
#         super().m2()
#         super().m3()


# c1=Child()
# c1.clsmthd()


# #1.Accesing properties of parent clas using super() in Child's constructor
# # class Parent():
# #     a=10
# #     def __init__(self):
# #         self.b=20

# #     def m1(self):
# #         print("Parent instance  method")

# #     @classmethod
# #     def m2(cls):
# #         print("parent class Class Method")

# #     @staticmethod
# #     def m3():
# #         print("parent class Static Method")

# # class Child(Parent):
# #     a=80
# #     def __init__(self):
# #         self.b=100
# #         super().__init__()
# #         print("a=",self.a)
# #         print("Parent a:",super().a)
# #         print("b :",self.b)#note.you cannot use instance variable with super() it gives error  so use self
# #         super().m1()
# #         super().m2()
# #         super().m3()



# # c=Child()



# examples

class Employee():
    def ___init__(self,name,basic_salary):
        self.name = name
        self.basic_salary = basic_salary

    def calculate_salary(self):
        return self.basic_salary

class Manager(Employee):
    def ___init__(self, name, basic_salary,bonus):
        super().___init__(name, basic_salary)
        self.bonus = bonus
    
    
    def calculate_salary(self):
        salary = super().calculate_salary()
        return salary + self.bonus

        
class SeniorManager(Manager):
    def __init__(self, name, basic_salary, bonus,allowance):
        super().___init__(name, basic_salary, bonus)
        self.allowance = allowance

    def calculate_salary(self):
        salary =super().calculate_salary()
        return salary + self.bonus
        
s1 = SeniorManager("dipak",400,600,800)
print("Employee:", s1.name)
print("Basic Salary:", s1.basic_salary)
print("Bonus:", s1.bonus)
print("Allowance:", s1.allowance)
print("Final Salary:", s1.calculate_salary())


    