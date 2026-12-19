a = int(input())
b = int(input())
c = int(input())
d = int(input())

header = ""
for j in range(c, d + 1):
    header += "\t" + str(j)
print(header)

for i in range(a, b + 1):
    row = str(i)
    for j in range(c, d + 1):
        row += "\t" + str(i * j)
    print(row)
