#Reverse number using recursion

def reverse(num, rev = 0):
    count = len(str(num))
    digit = [int(d) for d in str(num)]
    digit.reverse()
    for d in digit:
        rev = rev * 10 + d

 
    return rev


num = 123456789
print(reverse(num))


# def reverse(num, rev = 0):
#     rev = int(str(num)[::-1])
#     return rev


# num = 123456789
# print(reverse(num))