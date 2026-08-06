import matplotlib.pyplot as plt
import numpy as np

# Data
x = np.array([1, 2, 3, 4, 5])
y1 = np.array([2, 4, 6, 8, 10])
y2 = np.array([10, 8, 6, 4, 2])

# Create two plots in one figure
plt.figure(figsize=(10, 4))

# First Plot
plt.subplot(1, 2, 1)
plt.plot(x, y1, marker="o", color="blue")
plt.title("Increasing Line Plot")
plt.xlabel("X Values")
plt.ylabel("Y Values")

# Second Plot
plt.subplot(1, 2, 2)
plt.plot(x, y2, marker="o", color="red")
plt.title("Decreasing Line Plot")
plt.xlabel("X Values")
plt.ylabel("Y Values")

# Name and Roll Number
plt.suptitle("Name: Anchal | Roll No: S121", fontsize=14)

# Adjust spacing
plt.tight_layout()

# Show Figure
plt.show()
