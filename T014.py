#Factors of a number

Number = 12
factor = []
for i in range(1, Number + 1):
    if Number % i == 0:
        #print(i, ", ") 
        factor.append(i)
print(factor)