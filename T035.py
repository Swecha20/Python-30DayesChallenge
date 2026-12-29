#Prime numbers between 1–100
"""
number = 100
prime = []

for i in range (1, number + 1):
    for j in range(2, i):
        if i % j == 0:
            break
    else:
        prime.append(i)

print(prime)
"""

number = 100
prime = []
i = 1
while i <= number:
    for j in range(2, i):
        if i % j == 0:
            break
    else:
        prime.append(i)
    i += 1

print(prime)