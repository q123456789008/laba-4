numbers = input("Enter numbers: ").split()
unique = []

for x in numbers:
    if numbers.count(x) == 1:
        unique.append(x)

print(*unique)
