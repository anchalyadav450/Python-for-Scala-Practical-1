# Name: Anchal Yadav
# Roll No: S121

import numpy as np

# Print student details
print("Name: Anchal Yadav")
print("Roll No: S121")

# Create a NumPy array
arr = np.array([10, 50, 30, 80, 20, 90, 40])

# Display original array
print("Original Array:", arr)

# Filter maximum values (greater than or equal to 50)
filter_arr = arr[arr >= 50]

# Display filtered array
print("Filtered Maximum Values:", filter_arr)
