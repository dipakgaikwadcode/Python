# class A:
#     def m1(self):
#         print("A m1 called")

# class B:
#     def m1(self):
#         def m1(self):
#             print("B m1 called")

# class C(A):
#     def m1(self):
#         print("C m1 is called")

# class D(C,B):
#     pass

# d1 = D()
# d1.m1()
# print(D.__mro__)




class D():
        pass
class E():
        pass

class F():
    def m1(self):
        pass

class B(D,E):
    def m1(self):
        pass


class C(D,F):
    def m1(self):
        pass

class A(B,C):
    def m1(self):
        pass


a=A()

print("MRO(A): ", A.__mro__)


































