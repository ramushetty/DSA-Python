# Given a positive integer n, write a function that returns the number of
#  set bits in its binary representation (also known as the Hamming weight).

 

# Example 1:

# Input: n = 11

# Output: 3

# Explanation:

# The input binary string 1011 has a total of three set bits.

# Example 2:

# Input: n = 128

# Output: 1

# Explanation:

# The input binary string 10000000 has a total of one set bit.

def hammingWeight(n: int) -> int:
    count = 0
    # bin(n).count("1")
    while n:
        n = n & (n-1)
        count +=1
    return count