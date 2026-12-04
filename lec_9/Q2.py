class StudentResult:
    def __init__(self, name, python_marks, dsa_marks, maths_marks):
        self.name = name
        self.python_marks = python_marks
        self.dsa_marks = dsa_marks
        self.maths_marks = maths_marks

    def calculate_total(self):
        return self.python_marks + self.dsa_marks + self.maths_marks

    def calculate_percentage(self):
        return self.calculate_total() / 3

    def check_result(self):
        if self.calculate_percentage() >= 40:
            return "Pass"
        else:
            return "Fail"

    def display_result(self):
        print("Student Name:", self.name)
        print("Total Marks:", self.calculate_total(), "/ 300")
        print("Percentage:", self.calculate_percentage(), "%")
        print("Result:", self.check_result())
        print("---------------------------")


s1 = StudentResult("Rahul", 85, 90, 80)
s2 = StudentResult("Priya", 70, 65, 75)
s3 = StudentResult("Amit", 30, 35, 25)

s1.display_result()
s2.display_result()
s3.display_result()



        
        

