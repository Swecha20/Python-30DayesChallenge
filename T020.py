#Harshad number

Number = 2025
total = 0
digits = [int(d) for d in str(Number)]

total = sum(digits)

if Number % total == 0:
    print ("Number is a Harshad number")
else:
    print ("Number is not a Harshad number")