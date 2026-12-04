#  Q1. 1. Student Profile
# Create a class named Student with the attributes roll_no, name, branch and semester. Initialize these attributes using __init__(). 
# Define a method display_details() to display the student's information. Create three Student objects and display their details.
# task: Define a method update_branch(new_branch) to change the branch of a student.

class Student:
    def __init__(self,roll_no,name,branch,semester):
         self.roll_no=roll_no
         self.name=name
         self.branch=branch
         self.semester=semester
    
    
    def display_details(self):
         print("Roll_no: ",self.roll_no)
         print("Name: ",self.name)
         print("Branch: ",self.branch)
         print("Semester: ",self.semester)
         print("*************\n")
    
s1=Student(101,"Pranay","CST",1)
s2=Student(102,"Praful","CST",1)   
s3=Student(103,"Daya","CST",1)


s1.display_details()
s2.display_details()
s3.display_details()

