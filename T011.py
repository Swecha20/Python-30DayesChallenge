#Nth term of Fibonacci series

number = 7
Temp1 = 0
Temp2 = 1
for i in range(1, number):
    Temp1, Temp2 = Temp2, Temp1 + Temp2
    
print(Temp1)