# A
# B C
# D E F
# G H I J
# K L M N O

n = 5 

num = 65

for i in range(1,n+1):
    for j in range(0,i):
        print(chr(num),end=" ")
        num += 1
    print()
