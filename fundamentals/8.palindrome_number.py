# 121 reverse == 121

def isPalindrome(num):

    if num < 0:
        return False

    original = num
    rev = 0
    while num != 0:
        last_digit = num % 10
        rev = (rev*10)+last_digit
        num = num // 10
    return original == rev

print(isPalindrome(121))
print(isPalindrome(122))