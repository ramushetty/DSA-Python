# A
# B B
# C C C
# D D D D
# E E E E E


n = 5 

# for i in range(0,n):
#     temp = 65+i
#     for j in range(0,i+1):
#         print(chr(temp),end=" ")
#     print()

for i in range(1,n+1):
    temp = 64+i
    print((chr(temp)+" ")*i)

