for i in range(1, 11):
    print(i, "=", i * i)

count = 0

for i in range(5):
    num = int(input("Enter Number: "))

    if num % 2 == 0:
        count += 1

print("Even Numbers =", count)
