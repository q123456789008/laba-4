text = input("Enter a string: ")
symbol = input("Enter a symbol: ")

first = text.find(symbol)
last = text.rfind(symbol)

if first != -1:
    if first == last:
        print(first)
    else:
        print(first, last)
