#Decoding digit sequences 1=A , 2=B , ....., 9=I,   26=Z

num = "123"
result = [""]

for i in range(len(num)):
    temp = []

    for j in result:
        digit = int(num[i])
        if digit != 0:
            temp.append(j + chr(64 + digit))
        if i > 0:
            digit = int(num[i-1:i+1])

            if 10 <= digit <= 26:
                temp.append(j[:-1] + chr(64 + digit))
    result = temp

print(result)