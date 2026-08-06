import matplotlib.pyplot as plt

# Data
categories = ["Data Structures", "Scala for DS", "Operating System", "Python for DS"]
scores = [65, 70, 74, 60]

# Explode Python for DS slice
explode = [0, 0, 0, 0.1]

# Pie Chart
plt.pie(scores, labels=categories, autopct="%1.1f%%", explode=explode, startangle=90)

# Name and Roll Number
plt.suptitle("Name: Anchal | Roll No: S121", fontsize=14)

# Chart Title
plt.title("Student Scores")

# Equal circle shape
plt.axis("equal")

# Show Chart
plt.show()
