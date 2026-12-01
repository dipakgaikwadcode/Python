#2,using function
# class Animal:
#     def sound(self):
#         print("Animal Shouts")

# class Birds:
#     def sound(self):
#         print("Birds sing")

# class Pets:
#     pass
#     # def sound(self):
#     #     print("Pets cry")

# def f1(obj):
#    for i in obj:
#        if hasattr(i,'sound'):
#             i.sound()
#        else:
#            print("Sound not found")
#        print()


# lobj=[Animal(),Birds(),Pets()]
# f1(lobj)

# f1(Animal())
# f1(Birds())
# f1(Pets())





#1.using Retreive class
# class Animal:
#     def sound(self):
#         print("Animal Shouts")
#
# class Birds:
#     def sound(self):
#         print("Birds sing")
#
# class Pets:
#     def sound(self):
#         print("Pets cry")
#
# class Retreive:
#     def __init__(self,obj):
#         obj.sound()
#
#
# Retreive(Animal())
# Retreive(Birds())
# Retreive(Pets())
#
#


# a1=Animal()
# r1=Retreive(a1)
# b1=Birds()
# r1=Retreive(b1)
# p1=Pets()
# r1=Retreive(p1)




# class Animal:
#     def sound(self):
#         print("Animal shouts")


# class Birds:
#     def sound(self):
#         print("birds sing")

# class Pet:
#     def sound(self):
#         print("pets cry")

# class Retrive:
#     def __init__(self,obj):
#         obj.sound()


# Retrive(Animal())
# Retrive(Pet())
# Retrive(Birds())
        




# # 2
# class Animal:
#     def sound(self):
#         print("Animal shouts")


# class Birds:
#     def sound(self):
#         print("birds sing")

# class Pet:
#     def sound(self):
#         print("pets cry")

# def f1(obj):
#     obj.sound()


# f1(Animal())


class UPIPayment:
    def pay(self, amount):
        print(f"Paid ₹{amount} using UPI.")


class CreditCardPayment:
    def pay(self, amount):
        print(f"Paid ₹{amount} using Credit Card.")


class CashPayment:
    def pay(self, amount):
        print(f"Paid ₹{amount} using Cash.")


def process_payment(payment, amount):
    payment.pay(amount)


upi = UPIPayment()
card = CreditCardPayment()
cash = CashPayment()

process_payment(upi, 500)
process_payment(card, 1500)
process_payment(cash, 300)