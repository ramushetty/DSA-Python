# Given an array of positive integers arr[] of size n, the task is to find second largest distinct element in the array.

# Note: If the second largest element does not exist, return -1.

# Examples:

# Input: arr[] = [12, 35, 1, 10, 34, 1]
# Output: 34
# Explanation: The largest element of the array is 35 and the second largest element is 34.

# Input: arr[] = [10, 5, 10]
# Output: 5
# Explanation: The largest element of the array is 10 and the second largest element is 5.

# Input: arr[] = [10, 10, 10]
# Output: -1
# Explanation: The largest element of the array is 10 there is no second largest element.

# two pass search
# first we find largest
# then find the second largest using condition arr[i] > second_largest and arr[i] != largest


def second_large_ele(nums):
    largest = -1
    second_large = -1
    for num in nums:
        if num > largest:
            second_large = largest
            largest = num
        elif num > second_large and num != largest:
            second_large = num
    return second_large

print(second_large_ele([12, 35, 1, 10, 34, 1]))