# Name: Anchal Yadav
# Roll No: S121

import pandas as pd

print("Name: Anchal Yadav")
print("Roll No: S121")

marks = pd.Series([87,80,92,72,88,76,95])

print("\nOriginal Series:")
print(marks)

print("\nMarks greater than 80:")

filtered = marks[marks > 80]

print(filtered)
