numbers = [12, 45, 23, 67, 89, 34, 56, 78, 90, 11]

print("Maximum =", max(numbers))
print("Minimum =", min(numbers))
print("Average =", sum(numbers) / len(numbers))

print("Ascending =", sorted(numbers))
print("Descending =", sorted(numbers, reverse=True))

numbers.append(100)
numbers.pop(0)

print("Updated List =", numbers)
