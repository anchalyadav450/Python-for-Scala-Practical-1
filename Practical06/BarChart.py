import matplotlib.pyplot as plt

# Data
categories = ["Data Structures", "Scala for DS", "Operating System", "Python for DS"]
scores = [65, 70, 74, 60]

# Bar Chart
plt.bar(categories, scores, color="skyblue")

# Name and Roll Number
plt.suptitle("Name: Anchal | Roll No: S121", fontsize=14)

# Chart Title
plt.title("Student Scores")

# Axis Labels
plt.xlabel("Subjects")
plt.ylabel("Scores")

# Rotate x-axis labels for better visibility
plt.xticks(rotation=15)

# Show Chart
plt.show()
