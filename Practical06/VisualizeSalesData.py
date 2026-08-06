import matplotlib.pyplot as plt

# Data
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

sales_2023 = [150, 200, 250, 300, 280, 350]
sales_2024 = [180, 220, 270, 320, 300, 400]

# Create Line Charts
plt.figure(figsize=(10, 5))

# 2023 Sales
plt.plot(months, sales_2023, color="blue", linestyle="--",
         marker="o", label="Sales 2023")

# 2024 Sales
plt.plot(months, sales_2024, color="green", linestyle="-",
         marker="s", label="Sales 2024")

# Name and Roll Number
plt.suptitle("Name: Anchal | Roll No: S121", fontsize=14)

# Title
plt.title("Monthly Sales Comparison (2023 vs 2024)")

# Axis Labels
plt.xlabel("Months")
plt.ylabel("Sales")

# Legend
plt.legend()

# Highlight Highest Sales Month of 2024
highest_sales = max(sales_2024)
highest_month = months[sales_2024.index(highest_sales)]

plt.annotate(
    f"Highest Sales\n{highest_month}: {highest_sales}",
    xy=(highest_month, highest_sales),
    xytext=("Apr", 380),
    arrowprops=dict(facecolor="black", arrowstyle="->"),
    fontsize=10
)

# Save Plot
plt.savefig("sales_comparison.png")

# Show Plot
plt.show()
