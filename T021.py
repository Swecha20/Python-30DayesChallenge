#Abundant number

Number = 12
total = 0
for i in range(1, Number):
    if Number % i == 0:
        total = total + i
if total > Number:
    print ("Number is Abundant number")
else:
    print ("Number is not Abundant number")