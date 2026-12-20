""" Problem: Subarrays with K Different Integers

Given an array of integers nums and an integer k, return the number of subarrays with exactly k different integers.

"""


def subarraysWithKDistinct(nums: list[int], k: int) -> int:

    def atMostK(nums, k):
        left = 0
        counts = {}
        total = 0

        for right in range(len(nums)):
            counts[nums[right]] = counts.get(nums[right], 0) + 1

            while len(counts) > k:
                counts[nums[left]] -= 1

                if counts[nums[left]] == 0:
                    del counts[nums[left]]

                left += 1

            total += right - left + 1

        return total

    return atMostK(nums, k) - atMostK(nums, k - 1)


# Example Usage
if __name__ == "__main__":
    nums = [1,2,1,2,3]
    k = 2
    print(subarraysWithKDistinct(nums, k))  # Output: 7

    nums = [1,2,1,3,4]
    k = 3
    print(subarraysWithKDistinct(nums, k))  # Output: 3





