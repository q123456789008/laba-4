def in_rhombus(x, y):
    return abs(x) + abs(y) <= 1


x = float(input("Enter x: "))
y = float(input("Enter y: "))
print(("NO", "YES")[in_rhombus(x, y)])
