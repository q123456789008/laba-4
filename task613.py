def biggest(a, b, c):
    return max(a, b, c)


a, b, c = map(int, input("Enter three numbers: ").split())
print(biggest(a, b, c))
