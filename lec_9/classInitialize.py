# class student:
#     def __init__(self,name):
        
#       self.name = name
#         # print("This is a constructor")
# s1 = student("Dayanand")
# s2 = student("Ramesh")
# print(s1.name)
# print(s2.name)



# # makes a class and accsess the methods and attributes of the class
# class student:
#     def __init__(self,name):
#         self.name = name
        
        
#     def display(self):
#             print("Student Name:", self.name)

# s1 = student("Dayanand")

# s1.display()




# # enncapsulation.  combine data and methods that operate on that data into a single unit called class.
# # It is the mechanism that binds together code and the data it manipulates, and keeps both safe from outside interference and misuse.  It is one of the fundamental concepts in object-oriented programming (OOP).

# class Student:
#     def __init__(details, name, course, roll_no):
#         details.name = name
#         details.course = course
#         details.roll_no = roll_no
# # method to display the details of the student
#     def display_details(details):
#         print("Student Name:", details.name)
#         print("Student Course:", details.course)
#         print("Student Roll No:", details.roll_no)
#         print("____________________________________")
        
        
# si = Student("Dayanand", "AI-ML", 3)
# s2 = Student("Praful", "AI-ML", 2)
# s3 = Student("Pranay", "AI-ML", 1)
# si.display_details()
# s2.display_details()
# s3.display_details()    



# # calculate student %
# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks

#     def calculate_percentage(self):
#         total_marks = sum(self.marks)
#         percentage = (total_marks / 300) * 100
#         return percentage
# s1 = Student("Dayanand", [90, 85, 95])
# s2 = Student("Pranay", [80, 70, 75])
# s3 = Student("Praful", [95, 90, 85])
# print("Percentage of", s1.name, "is:", s1.calculate_percentage())
# print("Percentage of", s2.name, "is:", s2.calculate_percentage())
# print("Percentage of", s3.name, "is:", s3.calculate_percentage())   




# # induvidual student %
# class Student:
#     def __init__(self, name,python_marks, java_marks, cpp_marks):
#         self.name = name
#         self.python_marks = python_marks
#         self.java_marks = java_marks
#         self.cpp_marks = cpp_marks

#     def calculate_percentage(self):
#         total_marks = sum([self.python_marks, self.java_marks, self.cpp_marks])
#         percentage = (total_marks / 300) * 100
#         individual_percentage ={
#             "Python": (self.python_marks / 100) * 100,
#             "Java": (self.java_marks / 100) * 100,
#             "C++": (self.cpp_marks / 100) * 100
#         }
        
#         return round(percentage, 2), individual_percentage

# s1 = Student("Dayanand", 90, 85, 95)
# s2 = Student("Pranay", 100, 90, 80)
# s3 = Student("Praful", 95, 90, 85)
# print("Percentage of", s1.name, "is:", s1.calculate_percentage()[0], "Individual Percentages:", s1.calculate_percentage()[1])
# print("Percentage of", s2.name, "is:", s2.calculate_percentage()[0], "Individual Percentages:", s2.calculate_percentage()[1])
# print("Percentage of", s3.name, "is:", s3.calculate_percentage()[0], "Individual Percentages:", s3.calculate_percentage()[1])   





# # Employee class with attributes and methods
# class Employee:
#     def __init__(self,name,basic_salary,bonus):
#         self.name = name
#         self.basic_salary = basic_salary
#         self.bonus = bonus
    
#     def calculate_total_salary(self):
#         total_salary = self.basic_salary + self.bonus
#         return total_salary 
    
# e1 = Employee("Dayanand", 500000000, 100000000)
# print("Day By Day salary of:", e1.name, "is:", e1.calculate_total_salary())




# # Bank Account class with attributes and methods
# class BankAccount:
#     def __init__(self, account_number, account_holder, balance):
#         self.account_number = account_number
#         self.account_holder = account_holder
#         self.balance = balance

#     def display_balance(self):
#         print("Account Number:", self.account_number)
#         print("Account Holder:", self.account_holder)
#         print("Balance:", self.balance)
#         print("____________________________________")
        
# A1 = BankAccount(123456789, "Dayanand", 1000000)
# A1.display_balance()



# # product price class with attributes and methods
# class product:
#         def __init__(self, product_name, product_price,product_quantity):
#             self.product_name = product_name
#             self.product_price = product_price
#             self.product_quantity = product_quantity

#         def display(self):
#             print("Product Name:", self.product_name)
#             print("Product Price:", self.product_price)
#             print("Product Quantity:", self.product_quantity)
#             total_price = self.product_price * self.product_quantity
#             return total_price
            
# s1 = product("Macbook", 1000000, 5)
# s1.display()


# sudent class with attributes and and two methods pass and fail if atleast 40%marks are there then pass otherwise fail
class student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_percentage(self):
        total_marks = sum(self.marks)
        percentage = (total_marks / 300) * 100
        return percentage

    def check_pass_fail(self):
        percentage = self.calculate_percentage()
        if percentage >= 40:
            return "Pass"
        else:
            return "Fail"
        
s1 = student("Dayanand", [90, 85, 95])
s2 = student("Pranay", [30, 20, 25])
print("Percentage of", s1.name, "is:", s1.calculate_percentage(), "%  Result:", s1.check_pass_fail())
print("Percentage of", s2.name, "is:", s2.calculate_percentage(), "%  Result:", s2.check_pass_fail())  
