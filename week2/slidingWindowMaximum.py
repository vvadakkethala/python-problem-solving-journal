""" Problem: Sliding Window Maximum

Given an array of integers nums and an integer k, return the maximum value in each sliding window of size k.

"""

from collections import deque

def maxSlidingWindow(nums: list[int], k: int) -> list[int]:
    if not nums:
        return []
    result = []
    dq = deque()  # stores indices
    for i, num in enumerate(nums):
        while dq and dq[0] <= i - k:
            dq.popleft()
        while dq and nums[dq[-1]] < num:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result

# Example Usage
if __name__ == "__main__":
    nums = [1,3,-1,-3,5,3,6,7]
    k = 3
    print(maxSlidingWindow(nums, k))  # Output: [3,3,5,5,6,7]
    # Additional test cases
    nums = [1, -1]
    k = 1
    print(maxSlidingWindow(nums, k))  # Output: [1, -1]

    nums = [9, 11]
    k = 2
    print(maxSlidingWindow(nums, k))  # Output: [11]

    nums = [4, -2]
    k = 2
    print(maxSlidingWindow(nums, k))  # Output: [4]

    nums = [1,3,1,2,0,5]
    k = 3
    print(maxSlidingWindow(nums, k))  # Output: [3,3,2,5]




