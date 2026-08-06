import matplotlib.pyplot as plt
import numpy as np

# Generate 100 random numbers (Normal Distribution)
data = np.random.normal(0, 1, 100)

# Histogram
plt.hist(data, bins=20, color="skyblue", edgecolor="black")

# Name and Roll Number
plt.suptitle("Name: Anchal | Roll No: S121", fontsize=14)

# Title
plt.title("Histogram of Normal Distribution")

# Axis Labels
plt.xlabel("Values")
plt.ylabel("Frequency")

# Add Grid
plt.grid(True)

# Show Plot
plt.show()
