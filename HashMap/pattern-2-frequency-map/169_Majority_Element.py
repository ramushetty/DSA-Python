# Given an array nums of size n, return the majority element.

# The majority element is the element that appears more than ⌊n / 2⌋ times. You may assume that the majority element always exists in the array.

 

# Example 1:

# Input: nums = [3,2,3]
# Output: 3
# Example 2:

# Input: nums = [2,2,1,1,1,2,2]
# Output: 2


def majorityElement(nums: List[int]) -> int:
    # element = 0
    # n = len(nums)
    # count = 0
    # for num in nums:
    #     if count == 0:
    #         element = num
    #         count = 1
    #     elif num == element:
    #         count += 1
    #     else:
    #         count -=1

    # temp_count = 0
    # for num in nums:
    #     if num == element:
    #         temp_count +=1

    # if temp_count > n//2:
    #     return element
    # return -1 

    freq = {}
    arr_length = len(nums)
    for num in nums:
        freq[num] = freq.get(num,0)+1
        if freq[num] > arr_length//2:
            return num
    return -1