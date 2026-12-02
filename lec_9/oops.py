# class Employee:
#     def __init__(self, name, age, salary):
#         self.name = name
#         self.age = age
#         self.salary = salary

#     def display(self):
#         print("Name: ",self.name)
#         print("Age: ",self.age)
#         print("Salary: ",self.salary)
#         print("________________")

# emp1 = Employee("Pranay", 14, 100000)
# emp2 = Employee("Akit", 25, 20000)
# emp3 = Employee("Amit", 24, 25000)
# emp1.display()
# emp2.display()
# emp3.display()



# class Employee:
#     def __init__(self, name, age, salary, blood_group, email):
#         self.name = name
#         self.age = age
#         self.salary = salary
#         self.blood_group = blood_group
#         self.email = email

#     def display(self):
#         print("Name:", self.name)
#         print("Age:", self.age)
#         print("Salary:", self.salary)
#         print("Blood Group:", self.blood_group)
#         print("Email:", self.email)
#         print("--------------------------")


# emp1 = Employee("Pranay", 19, 20000, "B+", "pranay@gmail.com")
# emp2 = Employee("Rahul", 22, 30000, "O+", "rahul@gmail.com")
# emp3 = Employee("Abhishek", 40, 50000, "A+", "abhishek@gmail.com")

# emp1.display()
# emp2.display()
# emp3.display()

# class Student:
#     def __init__(self, name, roll_no, age, course, marks):
#         self.name = name
#         self.roll_no = roll_no
#         self.age = age
#         self.course = course
#         self.marks = marks

#     def display(self):
#         print("Name:", self.name)
#         print("Roll No:", self.roll_no)
#         print("Age:", self.age)
#         print("Course:", self.course)
#         print("Marks:", self.marks)
#         print("____________________________________")


# s1 = Student("Pranay", 101, 19, "BTech AI/ML", 85)
# s2 = Student("Rahul", 102, 20, "BTech CSE", 90)
# s3 = Student("abhishek", 103, 30, "Btech biotech", 97 )
# s1.display()
# s2.display()
# s3.display()

class Bank:
     def __init__(self,AccNo,AccHolname,Balence):
         self.AccNo = AccNo
         self.AccHolname = AccHolname
         self.Balence = Balence
    
     def display(self):
         print("AccNo.:", self.AccNo)
         print("AccHolname:", self.AccHolname)
         print("Balence:", self.Balence)
         print("____________________________________")
        
s1 = Bank(1234567890,"Pranay",100000000)
s2 = Bank(2345678901,"Rahul", 9000000)
s3 = Bank(3456789012,"abhishek",970000)
s1.display()
s2.display()
s3.display()

s1.Balence = 40000
print("After", s1.Balence)
s1.display()