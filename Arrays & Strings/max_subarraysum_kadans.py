# Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
# Output: 6
# Explanation: The subarray [4,-1,2,1] has the largest sum 6.

def maxSubArray(nums: List[int]) -> int:
    if len(nums) == 1:
        return nums[0]
    max_sum = float('-inf')
    curr_sum = 0
    for num in nums:
        curr_sum += num
        if curr_sum > max_sum:
            max_sum = curr_sum
        if curr_sum < 0:
            curr_sum = 0

        # max_sum = max(max_sum, curr_sum)
        # curr_sum = max(curr_sum, 0)
    return max_sum
    