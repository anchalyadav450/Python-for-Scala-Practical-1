import matplotlib.pyplot as plt

# Data
categories = ["Data Structures", "Scala for DS", "Operating System", "Python for DS"]
scores = [65, 70, 74, 60]

# Horizontal Bar Chart
plt.barh(categories, scores, color="skyblue")

# Name and Roll Number
plt.suptitle("Name: Anchal | Roll No: S121", fontsize=14)

# Chart Title
plt.title("Student Scores")

# Axis Labels
plt.xlabel("Scores")
plt.ylabel("Subjects")

# Show Chart
plt.show()
