#Power of a number using recursion

import math

def power(base, power):
    solution = base ** power
    print(solution)

power(2,3)


# base = 2
# solution = 8

# power = 0

# while solution > 1:
#     if solution % base != 0:
#         print("Solution does not have exact integer power")
#         break
#     solution //= base
#     power += 1
# else:
#     print(f"Power is: {power}")
