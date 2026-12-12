# Input: nums = [2,0,2,1,1,0]

# Output: [0,0,1,1,2,2]

# Explanation:

# The array has two 0s, two 1s, and two 2s. Sorting them in-place places all 0s first, then all 1s, then all 2s.

def sortColors(nums):
    # zeros_count = 0
    # ones_count = 0
    # twos_count = 0
    # for num in nums:
    #     if num == 0:
    #         zeros_count +=1
    #     elif num == 1:
    #         ones_count +=1
    #     else:
    #         twos_count +=1

    # for i in range(len(nums)):
    #     if zeros_count > 0:
    #         nums[i] = 0
    #         zeros_count -=1
    #     elif ones_count > 0:
    #         nums[i] = 1
    #         ones_count -=1
    #     else:
    #         nums[i] = 2
    #         twos_count -=1
    n = len(nums)
    low = 0
    mid = 0
    high = n-1

    while mid <= high:
        if nums[mid] == 0:
            temp = nums[low]
            nums[low] = nums[mid]
            nums[mid] = temp
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            temp = nums[mid]
            nums[mid] = nums[high]
            nums[high] = temp
            high -=1

    return nums
print(sortColors([2,0,2,1,1,0]))
print(sortColors([1,0,2]))