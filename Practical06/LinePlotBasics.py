import matplotlib.pyplot as plt

# Data
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

# Line Plot
plt.plot(x, y, marker='o')

# Name and Roll Number (Top)
plt.suptitle("Name: Anchal | Roll No: S121", fontsize=14)

# Question Title
plt.title("Simple Line Plot")

# Axis Labels
plt.xlabel("Numbers")
plt.ylabel("Doubles")

# Show Plot
plt.show()
