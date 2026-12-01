
# 4 using super() in multilevel inheritance

class A:
    def m1(self):
        print("A class m1")
class B(A):
    def m1(self):
        print("B class m1")

class C(B):
    def m1(self):
        #A.m1(self)
        super(B,self).m1()
        print("c class m2=1")



c1 = C()
c1.m1()













1.#accesing properties of parent class using super() in child constructor 

# class Parent():
#     a = 10
#     def __init__(self):
#         self.b = 20

#     def m1(self):
#         print("Parent instance method")

#     @classmethod
#     def m2(cls):
#         print("parent class class method")

#     @staticmethod
#     def m3():
#         print("parent class static method")

# class Child(Parent):
#       a = 80
#       def __int__(self):
#           self.b = 100
#           super().__init__()
#           print("a=",self.b)
#           print("Parent a:",super().a)
#           print("b :",self.b) #note you cannot use instance variable with super() it gives errorr so use self
#           super().m1()
#           super().m2()
#           super().m3()

