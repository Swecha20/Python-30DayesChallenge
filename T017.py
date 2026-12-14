#Perfect number

Number = 28
total = 0
for i in range(1, Number):
    if Number % i == 0:
        total = total + i
print(total)