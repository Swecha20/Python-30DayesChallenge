#Strong number

number = 145
total = 0
for i in str(number):
    digit = int(i)
    factorial = 1
    for j in range(1, digit + 1):
        factorial = factorial * j
    total = total + factorial

if total == number:
    print ("Number is a Strong number")
else:
    print ("Number is not a Strong number")
    
            
            






#Total = 1
#for i in range(1, Number + 1):
#    Total = Total * i
#print(Total)
