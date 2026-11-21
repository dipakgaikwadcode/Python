#4.Multiple
"""
 A      B
  \    /
   \  /
    C

"""
class Parent1:
    def m1(self):
        print("Parent1 method")

class Parent2:
    def m2(self):
        print("Parent2 method")

class Child(Parent1,Parent2):
    def m3(self):
        print("Child method")

c1=Child()
c1.m1()
c1.m2()
c1.m3()



#3.Heirarchical
"""
      A
   /  |  \
   B  C  D
"""
# class Parent:
#     def m1(self):
#         print("Parent method")
#
# class Child1(Parent):
#     def m2(self):
#         print("Child1 m1 method")
#
# class Child2(Parent):
#     def m3(self):
#         print("Child2 m2 method")
#
# c1=Child1()
# c1.m1()
# c1.m2()
#
# print("_________________")
# c2=Child2()
# c2.m1()
# c2.m3()
#



#2.Mulitlevel Inheritance
"""
A
|
B
|
C
"""
# class GParent:
#     def m1(self):
#         print("Gparent m1")
#
# class Parent(GParent):
#     def m2(self):
#         print("Parent m2")
#
# class Child(Parent):
#     def m3(self):
#         print("Child m3")
#
# c1=Child()
# c1.m1()
# c1.m2()
# c1.m3()

#1.Single Inheritance
"""
    A
    |
    |
    B
"""
#class Parent:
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