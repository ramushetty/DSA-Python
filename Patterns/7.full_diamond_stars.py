#      *
#     * *
#    * * *
#   * * * *
#  * * * * *
#   * * * *
#    * * *
#     * *
#      *


n = 5

# for i in range(1,n+1):
#     for j in range(0,n-i):
#         print(" ",end="")
#     for k in range(0,i):
#         print("* ",end="")
#     print()

# for i in range(1,n):
#     for j in range(0,i):
#         print(" ",end="")
#     for k in range(0,n-i):
#         print("* ",end="")
#     print()

for i in range(1,n+1):
    print(" "*(n-i) + "* "*i)
for i in range(n-1,0,-1):
    print(" "*(n-i)+"* "*i)


