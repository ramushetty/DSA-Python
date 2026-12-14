# Input: s = "A man, a plan, a canal: Panama"
# Output: true
# Explanation: "amanaplanacanalpanama" is a palindrome.


def isPalindrome(s: str) -> bool:
    left = 0
    right = len(s)-1
    while left < right:
        first_char = s[left]
        last_char = s[right]
        if not first_char.isalnum():
            left += 1
            continue
        if not last_char.isalnum():
            right -= 1
            continue
        if first_char.lower() != last_char.lower():
            return False
        left +=1
        right -=1
    return True 