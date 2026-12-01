# * * * * *
#   * * *
#     *
#     *
#   * * *
# * * * * *


n = 3 

# for i in range(1,n+1):
#     for _ in range(1,i):
#         print(" ",end="")
#     for _ in range(0,2*(n-i)+1):
#         print("*",end="")
#     print()
# for i in range(n,0,-1):
#     for _ in range(1,i):
#         print(" ",end="")
#     for _ in range(0,2*(n-i)+1):
#         print("*",end="")
#     print()

for i in range(1,n+1):
    print("  "*(i-1) + "* "*(2*(n-i)+1))
for i in range(n,0,-1):
    print("  "*(i-1) + "* "*(2*(n-i)+1))
