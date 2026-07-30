# Name: Anchal Yadav
# Roll No: S121

import pandas as pd

print("Name: Anchal Yadav")
print("Roll No: S121")

student = {
    "Anchal":87,
    "Aman":80,
    "Riya":92,
    "Rahul":72,
    "Priya":88
}

series = pd.Series(student)

print("\nPandas Series:")
print(series)
