# Binary number

number = 20

binary = ""
octa = ""
hexa = ""
digits = "0123456789ABCDEF"

while number > 0:
    rem = number % 2
    binary = str(rem) + binary
    number = number//2

print(binary)

number = 20
while number > 0:
    rem2 = number % 8
    octa = str(rem2) + octa
    number = number//2

print(octa)

number = 20
while number > 0:
    rem3 = number % 16
    hexa = digits[rem3] + hexa
    number = number//2

print(hexa)