# 15 14 13 12 11
# 1 0 9 8 7
# 4 5 6
# 3 2
# 1

n = 5
num = n*(n+1)//2
for i in range(1,n+1):
    for j in range(0,n-i+1):
        print(num,end=" ")
        num -=1
    print()