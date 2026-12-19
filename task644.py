def in_square(x, y):
    return abs(x) <= 1 and abs(y) <= 1


x = float(input("Enter x: "))
y = float(input("Enter y: "))
print(("NO", "YES")[in_square(x, y)])
