code = input("Enter encoded string: ")
parts = []
count = ""

for ch in code:
    if ch.isdigit():
        count += ch
    else:
        if count == "":
            parts.append(ch)
        else:
            parts.append(ch * int(count))
        count = ""

print("".join(parts))
