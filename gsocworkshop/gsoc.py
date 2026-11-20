import matplotlib.pyplot as plt

subjects=["python","java","c++","javascript"]
students=[20,15,30,35]

# create a bar chart
plt.bar(subjects,students,color='blue')
# add title and labels
plt.title("Number of Students in Different Subjects")
plt.xlabel("Subjects")
plt.ylabel("Number of Students")
# show the plot
plt.show()
