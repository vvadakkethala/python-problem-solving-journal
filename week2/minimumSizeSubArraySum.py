""" Problem: Minimum Size Subarray Sum : Given an array of positive integers nums and a positive integer target, return the minimal length of a contiguous subarray [numsl, numsl+1, ..., numsr-1, numsr] of which the sum is greater than or equal to target. If there is no such subarray, return 0."""


def min_sub_array_len(target: int, nums: list[int]) -> int:
    left = 0
    current_sum = 0
    min_length = float('inf')

    for right in range(len(nums)):
        current_sum += nums[right]
        while current_sum >= target:
            min_length = min(min_length, right - left + 1)
            current_sum -= nums[left]
            left += 1

    return min_length if min_length != float('inf') else 0


# Example usage:
# print(min_sub_array_len(7, [2,3,1,2,4,3]))  # Output: 2
print(min_sub_array_len(4, [1,4,4]))  # Output: 1
print(min_sub_array_len(11, [1,2,3,4,5]))  # Output: 3
print(min_sub_array_len(15, [1,2,3,4,5]))  # Output: 5
print(min_sub_array_len(15, [1,1,1,1,1,1,1,1]))  # Output: 0