numbers = list(map(int, input("Enter numbers: ").split()))

i_min = numbers.index(min(numbers))
i_max = numbers.index(max(numbers))
numbers[i_min], numbers[i_max] = numbers[i_max], numbers[i_min]

print(*numbers)
