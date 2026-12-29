# Given two strings s and t, return true if t is an anagram of s, and false otherwise.

 

# Example 1:

# Input: s = "anagram", t = "nagaram"

# Output: true

# Example 2:

# Input: s = "rat", t = "car"

# Output: false




def isAnagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    
    for i in set(s):
        if s.count(i) != t.count(i):
            return False
    return True

def isAnagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    counter = {}

    for chr in s:
        counter[chr] = counter.get(chr,0)+1

    for chr in t:
        if chr not in counter or counter[chr] == 0:
            return False 

        counter[chr] -= 1
    return True
    