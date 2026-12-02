# class Employee:
#     # this is the class body
#     pass
# emp1 = Employee

# # add info 

# emp1.name = "Ankit"
# emp1.employee_id = 24301

# print(emp1.name)
# print(emp1.employee_id)


# class Employee:
#     def __init__(self , name):
#         self.name = name


# class Employee:
#     def __init__(self , employee_id , name , designation):
#         self.employee_id = employee_id
#         self.name = name
#         self.designation = designation

    
#     def display_details(self):
#         print("Employee Id" , self.employee_id)
#         print("Name" , self.name)
#         print("Designation" , self.designation)


    
# emp1 = Employee(101 , "Harsh" , "Software Developer")
# emp2 = Employee(105 , "Sakshi" , "HR")
# emp3 = Employee(111 , "Pranay" , "Data Analyst")


# emp1.display_details()
# emp2.display_details()
# emp3.display_details()




class BankAccount:
    def __init__(self , account_number , holder_name , balance):
        self.account_number = account_number
        self.holder_name = holder_name
        self.balance = balance

    def display_account(self):
        print(self.account_number)
        print(self.holder_name)
        print(self.balance)


account1 = BankAccount(3201 , "Akash" , 25000)
account2 = BankAccount(4442 , "Madhav" , 40000)


account1.display_account()
account2.display_account()

account1.balance = 30000

print(account1.balance)
print(account2.balance)




