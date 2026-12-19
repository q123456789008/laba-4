with open("input.txt", "r") as f:
    n = int(f.readline())
    days = f.readline().split()

weeks = []
count = 0
for day in days[:n]:
    if day == "1":
        count += 1
    elif count > 0:
        weeks.append(count)
        count = 0
if count > 0:
    weeks.append(count)

with open("output.txt", "w") as f:
    f.write(str(len(weeks)) + "\n")
    f.write(" ".join(map(str, weeks)) + "\n")
