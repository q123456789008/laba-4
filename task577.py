words = input("Enter words: ").split(",")
unique = sorted(set(words))
print(",".join(unique))
