#     A
#    A B
#   A B C
#  A B C D
# A B C D E
#  A B C D
#   A B C
#    A B
#     A
n = 5
# ch = 64
# for i in range(1,n+1):
#     for _ in range(n-i):
#         print(" ",end="")
#     for j in range(1,i+1):
#         print(chr(ch+j),end=" ")
#     print()
# for i in range(n-1,0,-1):
#     for _ in range(n-i):
#         print(" ",end="")
#     for j in range(1,i+1):
#         print(chr(ch+j),end=" ")
#     print()

for i in range(1,n+1):
    print(" "*(n-i) + " ".join([chr(65+j) for j in range(0,i)]))

for i in range(n-1,0,-1):
    print(" "*(n-i) + " ".join([chr(65+j) for j in range(0,i)]))
