# *        *
# **      **
# ***    ***
# ****  ****
# **********
# ****  ****
# ***    ***
# **      **
# *        *

n = 5
# for i in range(1,n+1):
#     for _ in range(0,i):
#         print("*",end="")
#     for _ in range(0,2*(n-i)):
#         print(" ",end="")
#     for _ in range(0,i):
#         print("*",end="")
#     print()
# for i in range(n-1,-1,-1):
#     for _ in range(0,i):
#         print("*",end="")
#     for _ in range(0,2*(n-i)):
#         print(" ",end="")
#     for _ in range(0,i):
#         print("*",end="")
#     print()

for i in range(1,n+1):
    print("*"*i + " "*(2*(n-i))+"*"*i)
for i in range(n-1,-1,-1):
    print("*"*i + " "*(2*(n-i))+"*"*i)