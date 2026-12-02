# A B C D E F G
#  A B C D E F
#   A B C D 
#    A B C
#     A B
#      A

n = 7 

# for i in range(1,n+1):
#     for _ in range(0,i-1):
#         print(" ",end="")
#     for j in range(0,n):
#         print(chr(65+j),end=" ")
#     print()

for i in range(n):
    print(" "*i + " ".join([chr(65+j) for j in range(0,n-i)]))
