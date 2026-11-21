# class Test:
#     def m1(self):
#         def calc(n1,n2):
#             print(f"{n1} - {n2}")
#             print("Addition:",n1+n2)
#             print("substraction:",n1-n2)
#             print("multiplication:",n1*n2)
#             print("*******************************")

#         #calc(10,20)
#         #calc(2,3)
#         return calc


# t1=Test()
# f1=t1.m1()  #f1=calc   #function aliasing
# f1(10,20)






# class Employee:
#     def accept(self, emp_id, emp_name, basicsalary):
#         self.emp_id = emp_id
#         self.emp_name = emp_name
#         self.basicsalary = basicsalary

#     def calculate_hra(self):
#         self.hra = 0.20 * self.basicsalary

#     def calculate_da(self):
#         self.Da = self.basicsalary * 0.10

#     def calculate_total_salary(self):
#         self.calculate_da()
#         self.calculate_hra()
#         self.totalsalary = self.basicsalary + self.hra + self.Da

#     def display(self):
#         self.calculate_total_salary()
#         print("Employee ID:", self.emp_id)
#         print("Employee Name:", self.emp_name)
#         print("Salary:", self.basicsalary)
#         print("HRA:", self.hra)
#         print("DA:", self.Da)
#         print("Total Salary:", self.totalsalary)


# a = Employee()
# a.accept(101, "Dips", 45000)
# a.display()


class Student():
    def accept(self,rollno,name,m1,m2,m3,m4,m5):
        self.rollno = rollno
        self.name = name
      
