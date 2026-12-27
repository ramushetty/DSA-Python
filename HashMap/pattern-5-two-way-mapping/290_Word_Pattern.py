
# Given a pattern and a string s, find if s follows the same pattern.

# Here follow means a full match, such that there is a bijection between a letter in pattern and a non-empty word in s. Specifically:

# Each letter in pattern maps to exactly one unique word in s.
# Each unique word in s maps to exactly one letter in pattern.
# No two letters map to the same word, and no two words map to the same letter.
 

# Example 1:

# Input: pattern = "abba", s = "dog cat cat dog"

# Output: true

# Explanation:

# The bijection can be established as:

# 'a' maps to "dog".
# 'b' maps to "cat".
# Example 2:

# Input: pattern = "abba", s = "dog cat cat fish"

# Output: false






def wordPattern(pattern: str, s: str) -> bool:
    s_list = s.split(" ")
    if len(s_list) != len(pattern):
        return False
    dictt1 = {}
    dictt2 = {}
    for index in range(len(pattern)):
        if pattern[index] in dictt1 and dictt1[pattern[index]] != s_list[index] or \
            s_list[index] in dictt2 and dictt2[s_list[index]] != pattern[index]:
            return False
        dictt1[pattern[index]] = s_list[index]
        dictt2[s_list[index]] = pattern[index]

    return True 