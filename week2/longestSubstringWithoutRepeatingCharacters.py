""" Problem: Longest Substring Without Repeating Characters.

Given a string s, find the length of the longest substring without repeating characters.
"""

def length_of_longest_substring(s: str) -> int:
    seen = set()
    left = 0
    max_length = 0

    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        max_length = max(max_length, right - left + 1)

    return max_length



# Example usage:
if __name__ == "__main__":
    s = "abcabcbb"
    print(length_of_longest_substring(s))  # Output: 3
    
    s = "bbbbb"
    print(length_of_longest_substring(s))  # Output: 1

    s = "pwwkew"
    print(length_of_longest_substring(s))  # Output: 3

    s = ""
    print(length_of_longest_substring(s))  # Output: 0