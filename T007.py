Year = 2024
if Year % 4 == 0 or Year % 400 == 0 and Year % 100 != 0:
    print("This is a Leap Year")
else:
    print("This is not a Leap Year")