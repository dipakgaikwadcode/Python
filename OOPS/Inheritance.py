#3.constructors with parameter in parent and child

class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def persondetails(self):
        print("name:",self.name)
        print("age:",self.age)

class Employee(Person):
    def __init__(self,empid,salary,name,age):
        super().__init__(name,age)
        self.empid=empid
        self.salary=salary

    def empdetails(self):
        print("empid:",self.empid)
        self.persondetails()
        print("salary:",self.salary)

e1=Employee(101,45000,"Tom",45)
e1.empdetails()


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