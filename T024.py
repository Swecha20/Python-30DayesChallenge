number1 = int(input("Enter first number: "))
number2 = int(input("Enter second number: "))

maxnumber = max(number1, number2)
while True:
    if maxnumber % number1 == 0 and maxnumber % number2 == 0:
        print ("LCM is ", maxnumber)
        break
    maxnumber += 1