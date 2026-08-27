import seaborn as sns
import matplotlib.pyplot as plt

# Load the tips dataset
tips = sns.load_dataset("tips")

# Create scatter plot
sns.scatterplot(x="total_bill", y="tip", data=tips)

# Add name and roll number at the top
plt.title("Total Bill vs Tip\nName: Anchal Yadav    Roll No: S121")

# Display the plot
plt.show()
