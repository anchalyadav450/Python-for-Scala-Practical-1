students = {
    "Amit": 78,
    "Neha": 85,
    "Riya": 92,
    "Karan": 88,
    "Anjali": 95
}

for name, marks in students.items():
    print(name, ":", marks)

average = sum(students.values()) / len(students)

print("Class Average =", average)

highest = max(students, key=students.get)

print("Top Student =", highest)
print("Marks =", students[highest])
