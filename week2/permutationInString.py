""" Problem: Permutation in String

Given two strings s1 and s2, return true if s2 contains a permutation of s1, or false otherwise.
In other words, return true if one of s1's permutations is the substring of s2.
"""

def checkInclusion(s1: str, s2: str) -> bool:
    from collections import Counter
    s1_count = Counter(s1)
    window_count = Counter()
    left = 0
    for right in range(len(s2)):
        window_count[s2[right]] += 1
        if right - left + 1 > len(s1):
            if window_count[s2[left]] == 1:
                del window_count[s2[left]]
            else:
                window_count[s2[left]] -= 1
            left += 1
        if window_count == s1_count:
            return True
    return False


# Example Usage
if __name__ == "__main__":
    print(checkInclusion("ab", "eidbaooo"))  # Output: True
    print(checkInclusion("ab", "eidboaoo"))  # Output: False
    print(checkInclusion("abc", "bbbca"))  # Output: True
    print(checkInclusion("abcd", "dcba"))  # Output: True
    print(checkInclusion("a", "a"))  # Output: True
    print(checkInclusion("abc", "cba"))  # Output: True
    print(checkInclusion("abc", "def"))  # Output: False

