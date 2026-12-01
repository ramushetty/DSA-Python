# 1*2*3*4
# 5*6*7*8
# 9*10*11*12
# 13*14*15*16

n = 4 
num = 1
# for i in range(n):
#     for j in range(0,n):
#         print(num,end="")
#         num +=1
#         if  j < n-1:
#             print("*",end="")
#     print()

for i in range(n):
    row = []
    for j in range(n):
        row.append(str(num))
        num +=1 
    print("*".join(row))
