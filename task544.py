text = input("Enter a string: ")
counts = {}

for ch in text:
    if ch in counts:
        counts[ch] += 1
    else:
        counts[ch] = 1

for ch, amount in counts.items():
    print(f"{ch}, {amount}")
