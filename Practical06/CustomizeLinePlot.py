import matplotlib.pyplot as plt

# Data
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

# Customized Line Plot
plt.plot(x, y, color="red", linestyle="--", marker="o")

# Name and Roll Number
plt.suptitle("Name: Anchal | Roll No: S121", fontsize=14)

# Graph Title
plt.title("Customized Line Plot")

# Axis Labels
plt.xlabel("Numbers")
plt.ylabel("Doubles")

# Display the graph
plt.show()
