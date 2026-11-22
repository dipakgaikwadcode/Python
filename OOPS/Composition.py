# class Math:
#     a=10
#     def __init__(self):
#         self.b=20
#     def summ(self):
#         return self.a+self.b

# class Call:
#     def __init__(self):
#         self.m=Math()

#     def m1(self):
#         print("a=",self.m.a)
#         print("b=",self.m.b)
#         print("sum=",self.m.summ())

# c=Call()
# c.m1()


# Question: Library Management System 📚

# class Book:
#     def __init__(self,title,author):
#         self.title = title
#         self.author = author

#     def display_book(self):
#         print("The title is:",self.title)
#         print("And author:",self.author)

# class Library:
#     def __init__(self,library_name,title,author):
#         self.library_name = library_name
#         self.b = Book(title,author)   #composition

#     def show_library(self):
#         print("library name:",self.library_name)
#         self.b.display_book()


# c1 = Library("shubham library","python book","dipak gaikwad")

# c1.show_library()


    
        # Scenario: Car Rental System     # 



class Engine:
       def __init__(self,engine_type,horsepower):
              self.engine_type = engine_type
              self.horsepower = horsepower

       def display_engine(self):
              print("engine type:",self.engine_type)
              print("horsepower:",self.horsepower)
              
              

class Car:
       def __init__(self,brand,model,engine_type,horsepower):
              self.brand = brand
              self.model = model
              self.a = Engine(engine_type,horsepower)


       def display_car(self):
              print("Car Brand:",self.brand)
              print("model:",self.model)
              self.a.display_engine()


b = Car("Toyota","Fortuner","Diesal","204")
b.display_car()
              
              

            
              
              


        
              


