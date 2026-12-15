number1 = 12
number2 = 20
total = 1

for i in range(1, min(number1, number2) + 1):
  if number1 % i == 0 and number2 % i == 0:
    total = i

print(f"HCF of {number1} and {number2} is {total}")