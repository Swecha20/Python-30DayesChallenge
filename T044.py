#Largest/smallest element in array using recursion

def array(num):
    return max(num), min(num)

num = [37, 44, 75, 24, -11, -5]

print(array(num))