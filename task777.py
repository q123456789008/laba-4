import random


def write_random(filename, n):
    numbers = []
    for _ in range(n):
        numbers.append(str(random.randint(1, 1000)))
    with open(filename, "w") as f:
        f.write(" ".join(numbers))


name = input("Enter file name: ")
count = int(input("Enter n: "))
write_random(name, count)
