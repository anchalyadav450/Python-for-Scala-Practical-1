# Name: Anchal Yadav
# Roll No: S121

import pandas as pd

print("Name: Anchal Yadav")
print("Roll No: S121")

df = pd.read_csv("student_performance.csv")

print("\nStatistical Information:")
print(df.describe())

