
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



def task1():
    for i in range(1,6):
        print(i)


def task2():
    for i in ["A","B","C","D","E"]:
        print(i)


task2()