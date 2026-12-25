# Given two binary strings a and b, return their sum as a binary string.

 

# Example 1:

# Input: a = "11", b = "1"
# Output: "100"
# Example 2:

# Input: a = "1010", b = "1011"
# Output: "10101"

def addBinary(a: str, b: str) -> str:
        result = ""
        carry = 0
        summ = 0
        i = len(a)-1
        j = len(b)-1
        while i >= 0 or j >= 0:
            summ = carry
            if i >= 0:
                summ += int(a[i])
                i -= 1
            if j >= 0:
                summ += int(b[j])
                j -= 1
            if summ > 1:
                carry = 1
            else:
                carry = 0
            if summ % 2 == 0:
                result += str(0)
            else:
                result += str(1)
        if carry:
            result += str(carry)
        return result[::-1]