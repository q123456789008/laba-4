def is_triangle(a, b, c):
    return a + b > c and a + c > b and b + c > a


a, b, c = map(float, input("Enter sides: ").split())
print(is_triangle(a, b, c))
