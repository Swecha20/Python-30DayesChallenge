#Armstrong number 

number = 153
temp = 0
total = 0
count = len(str(number))
digit = [int(d) for d in str(number)]

temp = [int(digits)**count for digits in digit]
total = sum(temp)

if number == total:
    print ("Number is a Armstrong number")
else:
    print ("Number is not a Armstrong number")