""" Problem: Longest Repeating Character Replacement

Given a string s and an integer k, you can choose any character of the string and change it to any other uppercase English character. You can perform this operation at most k times.

Return the length of the longest substring containing the same letter you can get after performing the above operations.
"""

def characterReplacement(s: str, k: int) -> int:
    left = 0
    count = {}
    max_freq = 0
    max_length = 0
    
    for right in range(len(s)):
        count[s[right]] = count.get(s[right], 0) + 1
        max_freq = max(max_freq, count[s[right]])

        while (right - left + 1) - max_freq > k:
            count[s[left]] -= 1
            left += 1

        max_length = max(max_length, right - left + 1)

    return max_length


# Example Usage
if __name__ == "__main__":
    print(characterReplacement("ABAB", 2))  # Output: 4
    print(characterReplacement("AABABBA", 1))  # Output: 4
    print(characterReplacement("CCCFFFFFFFFFCCCCCCCCCCCFF", 4))  # Output: 15