#     *   
#    * *
#   * * *
#  * * * *
# * * * * *

n = 5

# method-1
# for i in range(1,n+1):
#     for j in range(0,n-i):
#         print(" ",end="")
#     for j in range(0,i):
#         print("*",end=" ")
#     print()

# method-2
for i in range(1,n+1):
    print(" "*(n-i) + "* "*i)


