#Permutations (nPr)

n = 6
r = 2

temp1 = 1
temp2 = 1

for i in range(1, n + 1):
    temp1 = temp1 * i

for j in range(1, (n - r) + 1):
    temp2 = temp2 * j

print(temp1 / temp2)