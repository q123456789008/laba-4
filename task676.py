def is_geometric(seq):
    ratio = seq[1] / seq[0]
    for i in range(1, len(seq) - 1):
        if seq[i + 1] != seq[i] * ratio:
            return False
    return True


numbers = list(map(float, input("Enter numbers: ").split()))
print(is_geometric(numbers))
