""" Problem: Find All Anagrams in a String

Given two strings s and p, return an array of all the start indices of p's anagrams in s. You may return the answer in any order.

"""

def findAnagrams(s: str, p: str) -> list[int]:
    from collections import Counter
    p_count = Counter(p)
    window_count = Counter()
    result = []
    left = 0
    for right in range(len(s)):
        window_count[s[right]] += 1
        if right - left + 1 > len(p):
            if window_count[s[left]] == 1:
                del window_count[s[left]]
            else:
                window_count[s[left]] -= 1
            left += 1
        if window_count == p_count:
            result.append(left)
    return result


# Example Usage
if __name__ == "__main__":
    print(findAnagrams("cbaebabacd", "abc"))  # Output: [0, 6]
    print(findAnagrams("abab", "ab"))  # Output: [0, 1, 2]
    print(findAnagrams("af", "f"))  # Output: [1]
    print(findAnagrams("af", "a"))  # Output: [0]
    print(findAnagrams("af", "af"))  # Output: [0]


