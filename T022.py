#Friendly pair
number1 = 6
number2 = 28
sum1 = 0
sum2 = 0

for i in range(1, number1 + 1):
    if number1 % i == 0:
        sum1 = i + sum1

for j in range(1, number2 + 1):
    if number2 % j == 0:
        sum2 = j + sum2
        
        
if sum1 * number2 == sum2 * number1:
    print(f"{number1} and {number2} are Friendly Pair")
else:
    print(f"{number1} and {number2} are not Friendly Pair")
