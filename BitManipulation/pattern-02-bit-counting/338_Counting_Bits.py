# Given an integer n, return an array ans of length n + 1 such that for each i (0 <= i <= n), ans[i] is the number of 1's in the binary representation of i.

# Do not solve it with built-in functions (i.e., like __builtin_popcount in C++).
 

# Example 1:

# Input: n = 2
# Output: [0,1,1]
# Explanation:
# 0 --> 0
# 1 --> 1
# 2 --> 10
# Example 2:

# Input: n = 5
# Output: [0,1,1,2,1,2]
# Explanation:
# 0 --> 0
# 1 --> 1
# 2 --> 10
# 3 --> 11
# 4 --> 100
# 5 --> 101

def countBits(n: int) -> list[int]:
    # result = [0]
    # for i in range(1,n+1):
    #     temp = i
    #     count = 0
    #     while temp:
    #         temp = temp & (temp-1)
    #         count +=1
    #     result.append(count)
    # return result

    result = [0]*(n+1)
    for i in range(1,n+1):
        result[i] = result[i>>1] + (i&1)
    return result