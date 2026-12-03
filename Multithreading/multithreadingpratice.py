
from threading import *
import time
# print(current_thread().name)


# def f1():
#     for i in range(5):
#         time.sleep(1)
#         print("Child thread")

# f1()

# for  i in range(5):
#     time.sleep(1)
#     print("Main thread")

# print(current_thread().name)


# 1 creating a thread without class

# def f1():
#     for i in range(5):
#         time.sleep(1)
#         print("Child thread")



# th1 = Thread(target=f1)
# th1.start()


# for  i in range(5):
#     time.sleep(1)
#     print("Main thread")



# def task1():
#     for i in range(1,6):
#         print(i)


# def task2():
#     for i in ["A","B","C","D","E"]:
#         print(i)


# th1 = Thread(target=task1)
# th2 = Thread(target=task2)
# th1.start()
# th2.start()


from threading import Thread

# class BankAccount:
#     def __init__(self):
#         self.balance = 10000

#     def deposit(self, amount):
#         self.balance += amount

#     def withdraw(self, amount):
#         self.balance -= amount


# account = BankAccount()

# def deposit_task():
#     account.deposit(2000)
#     account.deposit(3000)

# def withdraw_task():
#     account.withdraw(1000)
#     account.withdraw(2000)


# t1 = Thread(target=deposit_task)
# t2 = Thread(target=withdraw_task)

# t1.start()
# t2.start()

# print(account.balance)


# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

#     def display_details(self):
#         print("Name of Student:",self.name)
#         print("Marks of Student:",self.marks)


#     def calculate_result(self):
#         if self.marks >= 40:
#             print("Result: Pass")
#         else:
#             print("Result: Fail")


# s1 = Student("dipak",67)
# s2 = Student("ram",98)


# def student1_task():
#     s1.display_details()
#     s1.calculate_result()

# def student2_task():
#     s2.display_details()
#     s2.calculate_result()


# th1 =Thread(target=student1_task)
# th2 =Thread(target=student2_task)

# th1.start()
# th2.start()



class MovieBooking:
    def __init__(self):
        self.seats = 5

    def book_ticket(self,customer_name,tickets):
        # self.customer_name = customer_name
        # self.tickets = tickets

         if self.seats >= tickets:
            self.seats -= tickets
            print(customer_name, "Booking Successful!")
            print("Remaining seats:", self.seats)

         else:
          print(customer_name, "Sorry, Seats not available")

s1 = MovieBooking()
s2 = MovieBooking()

def customer1_task():
   s1.book_ticket("dipak",4)

def customer2_task():
   s1.book_ticket("shubham",3)


th1 = Thread(target=customer1_task)
th2 = Thread(target=customer2_task)

th1.start()
th2.start()