# * * * * *
#   * * * *
#     * * *
#       * *
#         *


n = 5

for i in range(n,0,-1):
    for j in range(n-i):
        print("  ",end="")
    for k in range(0,i):
        print("* ",end="")
    print()

# for i in range(n,0,-1):
#     print("  "*(n-i)+ "* "*i)

# for i in range(5, 0, -1):
#     print("  " * (5-i) + "* " * i)