# Express as sum of two prime

number = 34
temp = []

for i in range(2, number + 1):
    for j in range(2, i):
        if i % j == 0:
            break
    else:
        temp.append(i)

for i in range(len(temp)):
    for j in range(i, len(temp)):
        if temp[i] + temp[j] == number:
            print(temp[i], temp[j])
