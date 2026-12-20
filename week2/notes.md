## Day 1 - Valid Palindrome
In this problem, we are asked to determine if a given string is a palindrome, considering only alphanumeric characters and ignoring cases. A palindrome reads the same forward and backward.

To solve this, we can:
1. Filter out non-alphanumeric characters and convert the remaining characters to lowercase.
2. Use two pointers, one starting from the beginning and the other from the end, to compare characters.
3. If all corresponding characters match, the string is a palindrome; otherwise, it is not.


## Day 2 - Two Sum II - Input Array Is Sorted
In this problem, we are given a 1-indexed array of integers that is already sorted in non-decreasing order and a target number. We need to find two numbers such that they add up to the target and return their indices as an array [index1, index2].

To solve this, we can:
1. Use two pointers, one starting from the beginning and the other from the end of the array.
2. Calculate the sum of the numbers at the two pointers.
3. If the sum equals the target, return the indices (1-indexed).
4. If the sum is less than the target, move the left pointer to the right.
5. If the sum is greater than the target, move the right pointer to the left.
6. Repeat until the two pointers meet.

## Day 3 - 3Sum
In this problem, we are asked to find all unique triplets in an array that sum up to zero.

To solve this, we can:
1. Sort the array.
2. Iterate through the array with an index `i`.
3. For each `i`, use two pointers `left` and `right` to find pairs that sum up with `nums[i]` to zero.
4. Skip duplicate elements to avoid duplicate triplets.
5. If the sum of the triplet is zero, add it to the result list.
6. If the sum is less than zero, move the `left` pointer to the right.
7. If the sum is greater than zero, move the `right` pointer to the left.
8. Continue until all triplets are found.

## Day 4 - Remove Duplicates from Sorted Array II
In this problem, we are asked to remove duplicates from a sorted array such that each element appears at most twice and return the new length.

To solve this, we can:
1. If the array has 2 or fewer elements, return its length.
2. Use a pointer `j` starting at index 2 to track the position of the next unique element.
3. Iterate through the array starting from index 2 with a pointer `i`.
4. If `nums[i]` is not equal to `nums[j - 2]`, assign `nums[j] = nums[i]` and increment `j`.
5. Continue until the end of the array.
6. Return `j` as the new length of the array.

## Day 5 - Container With Most Water
In this problem, we are asked to find two lines in an array of non-negative integers that, together with the x-axis, form a container that holds the most water.

To solve this, we can:
1. Use two pointers, one starting from the beginning and the other from the end of the array.
2. Calculate the area formed by the lines at the two pointers and the x-axis.
3. Keep track of the maximum area found.
4. Move the pointer pointing to the shorter line inward, as moving the taller line won't increase the area.
5. Repeat until the two pointers meet.
6. Return the maximum area found.

## Day 6 - Find the Index of the First Occurrence in a String
In this problem, we are asked to find the index of the first occurrence of a substring (needle) in a given string (haystack). If the substring is not found, we return -1.

To solve this, we can:
1. Iterate through the haystack from index 0 to `len(haystack) - len(needle)`.
2. For each index, check if the substring of haystack starting at that index and having the length of needle matches the needle.
3. If a match is found, return the current index.
4. If no match is found after the iteration, return -1.

## Day 7 - Minimum Size Subarray Sum
In this problem, we are asked to find the minimal length of a contiguous subarray of which the sum is greater than or equal to a given target. If there is no such subarray, we return 0.

To solve this, we can:
1. Initialize two pointers, `left` and `right`, and a variable `current_sum` to keep track of the sum of the current window.
2. Initialize `min_length` to infinity.
3. Iterate through the array with the `right` pointer.
4. Add `nums[right]` to `current_sum`.
5. While `current_sum` is greater than or equal to the target, update `min_length` with the current window size and move the `left` pointer to the right, subtracting `nums[left]` from `current_sum`.
6. Continue until the `right` pointer reaches the end of the array.
7. Return `min_length` if it is not infinity, otherwise return 0.

## Day 8 - Longest Substring Without Repeating Characters
In this problem, we are asked to find the length of the longest substring without repeating characters in a given string.

To solve this, we can:
1. Initialize a set `seen` to keep track of characters in the current window.
2. Initialize two pointers, `left` and `right`, to represent the window boundaries.
3. Initialize `max_length` to 0.
4. Iterate through the string with the `right` pointer.
5. While the character at `right` is in `seen`, remove the character at `left` from `seen` and move `left` pointer to the right.
6. Add the character at `right` to `seen`.
7. Update `max_length` with the size of the current window.
8. Continue until the `right` pointer reaches the end of the string.
9. Return `max_length`.


## Day 9 - Longest Repeating Character Replacement
In this problem, we are asked to find the length of the longest substring containing the same letter after performing at most `k` character replacements.

To solve this, we can:
1. Initialize two pointers, `left` and `right`, and a dictionary `count` to keep track of character frequencies in the current window.
2. Initialize `max_freq` to 0 and `max_length` to 0.
3. Iterate through the string with the `right` pointer.
4. Update the count of the character at `right` and update `max_freq` with the maximum frequency in the current window.
5. While the window size minus `max_freq` is greater than `k`, decrement the count of the character at `left` and move `left` to the right.
6. Update `max_length` with the size of the current window.
7. Continue until the `right` pointer reaches the end of the string.
8. Return `max_length`.


## Day 10 - Permutation in String
In this problem, we are asked to determine if one string is a permutation of another string and is a substring of the second string.

To solve this, we can:
1. Use a sliding window approach with two pointers, `left` and `right`.
2. Maintain a counter for the characters in the first string.
3. Expand the window by moving the `right` pointer and updating the window counter.
4. If the window size exceeds the length of the first string, shrink the window by moving the `left` pointer and updating the window counter.
5. At each step, compare the window counter with the first string counter.
6. If they match, return `True`.
7. Continue until the `right` pointer reaches the end of the string.
8. If no match is found, return `False`.


## Day 11 - Find All Anagrams in a String
In this problem, we are asked to find all start indices of anagrams of a string `p` in another string `s`.

To solve this, we can:
1. Use a sliding window approach with two pointers, `left` and `right`.
2. Maintain a counter for the characters in `p` and a counter for the current window in `s`.
3. Expand the window by moving the `right` pointer and updating the window counter.
4. If the window size exceeds the length of `p`, shrink the window by moving the `left` pointer and updating the window counter.
5. At each step, compare the window counter with the `p` counter.
6. If they match, record the `left` pointer as a start index of an anagram.
7. Continue until the `right` pointer reaches the end of the string.
8. Return the list of start indices.


## Day 12 - Sliding Window Maximum
In this problem, we are asked to find the maximum value in each sliding window of size `k` in an array of integers.

To solve this, we can:
1. Use a deque to store indices of elements in the current window, maintaining a decreasing order of values.
2. Iterate through the array with a `right` pointer.
3. Remove indices from the front of the deque if they are out of the current window.
4. Remove indices from the back of the deque if the corresponding value is less than the current element.
5. Append the current index to the deque.
6. If the window has reached size `k`, record the value at the front of the deque as the maximum for the current window.
7. Continue until the `right` pointer reaches the end of the array.
8. Return the list of maximum values for each window.

## Day 13 - Subarrays with K Different Integers
In this problem, we are asked to find the number of subarrays with exactly `k` different integers.

To solve this, we can:
1. Define a helper function `atMostK` that returns the number of subarrays with at most `k` different integers.
2. Use a sliding window approach with two pointers, `left` and `right`.
3. Maintain a counter for the elements in the current window.
4. Expand the window by moving the `right` pointer and updating the counter.
5. If the number of distinct elements exceeds `k`, shrink the window by moving the `left` pointer and updating the counter.
6. Count the number of subarrays ending at `right` with at most `k` distinct elements.
7. Continue until the `right` pointer reaches the end of the array.
8. Return `atMostK(nums, k) - atMostK(nums, k - 1)` to get the number of subarrays with exactly `k` different integers.

