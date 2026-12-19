def is_arithmetic(seq):
    step = seq[1] - seq[0]
    for i in range(1, len(seq) - 1):
        if seq[i + 1] - seq[i] != step:
            return False
    return True


numbers = list(map(int, input("Enter numbers: ").split()))
print(is_arithmetic(numbers))
