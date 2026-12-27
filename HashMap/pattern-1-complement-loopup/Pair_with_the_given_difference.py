# Given an array, arr[] and an integer x, return true if there exists a pair of elements in the array whose absolute difference is x, otherwise, return false.

# Examples: 

# Input: arr[] = [5, 20, 3, 2, 50, 80], x = 78
# Output: true
# Explanation: The pair (2, 80) has an absolute difference of 78.

# Input: arr[] = [90, 70, 20, 80, 50], x = 45
# Output: false
# Explanation: No pair of elements has an absolute difference of 45.


def findPair(arr,target):

    st = set()
    for num in arr:
        if num-target in st or num+target in st:
            return True
        st.add(num)
    return False