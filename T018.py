#Perfect square
number = 20

for i in range(1, number +1):
    if i*i == number:
        print(i)
        break
else:
    print("Not a perfect square")