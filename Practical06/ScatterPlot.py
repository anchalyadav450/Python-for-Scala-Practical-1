import matplotlib.pyplot as plt

# Data
x = [5, 7, 8, 7, 6, 9, 5]
y = [99, 86, 87, 88, 100, 86, 103]

# Scatter Plot
plt.scatter(x, y, color="green", s=100)

# Name and Roll Number
plt.suptitle("Name: Anchal | Roll No: S121", fontsize=14)

# Title
plt.title("Scatter Plot")

# Axis Labels
plt.xlabel("X Values")
plt.ylabel("Y Values")

# Show Plot
plt.show()
