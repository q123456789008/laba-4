days = {"Sunday": 0, "Monday": 1, "Tuesday": 2, "Wednesday": 3,
        "Thursday": 4, "Friday": 5, "Saturday": 6}

number = int(input("Enter day number: "))

for name, index in days.items():
    if index == number:
        print(name)
