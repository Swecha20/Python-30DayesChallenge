#Automorphic number 376^2 = 141376 so 376 is in 141376

#Approach 1

number = 376
final = 0
total = 0

final = number ** 2

if str(final).endswith(str(number)):
    print(f"{number} is Automorphic number")

else:
    print(f"{number} is not an Automorphic number")


#Approach 2

# num = 25
# square = num * num

# num_list = list(str(num))
# square_list = list(str(square))

# flag = True

# for i in range(1, len(num_list) + 1):
#     if num_list[-i] != square_list[-i]:
#         flag = False
#         break

# if flag:
#     print(f"{num} is Automorphic Number")
# else:
#     print(f"{num} is not an Automorphic Number")
