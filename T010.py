#Fibonacci series up to n terms

number = 7
Temp1 = 0
Temp2 = 1
for i in range(1, number+1):
    print(Temp1, ", ")
    Temp1, Temp2 = Temp2, Temp1 + Temp2