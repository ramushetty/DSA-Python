#       1
#      1 1
#    1  2  1
#  1  3   3  1
# 1  4  6   4  1

n = 5

# triangle = []

# for i in range(0,n):
#     row = []

#     for j in range(0,i+1):
#         if j == 0 or j == i:
#             row.append(1)
#         else:
#             row.append(triangle[i-1][j-1]+triangle[i-1][j])
#     triangle.append(row)

# for i in range(0,n):
#     print(" "*(n-i),end="")
#     for ele in triangle[i]:
#         print(ele,end=" ")
#     print()


# ncr = n!/r!(n-r)!
# c = c*(i-j)//(j+1)
for i in range(0,n):
    print(" "*(n-i-1),end="")
    c = 1
    for j in range(0,i+1):
        print(c,end=" ")
        c = c*(i-j)//(j+1)
    print()
