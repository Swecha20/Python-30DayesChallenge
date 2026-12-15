number1 = 12
number2 = 18

temp1 = []
temp2 = []
finaltemp = []

for i in range(1, number1 + 1):
    if number1 % i == 0:
        temp1.append(i)

for j in range(1, number2 + 1):
    if number2 % j == 0:
        temp2.append(j)

for k in range(len(temp1)):
    for l in range(len(temp2)):
        if temp1[k] == temp2[l]:
            finaltemp.append(temp1[k])

print(max(finaltemp))