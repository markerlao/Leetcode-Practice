"""
242. Valid Anagram  (Easy)  -  Arrays & Hashing
https://leetcode.com/problems/valid-anagram/

The problem: Given two strings s and t, return True if t uses exactly the same letters as s
(same letters, same counts, any order).

TLDR
- An anagram means the same character counts, so I count the letters in both and compare.
- Different lengths mean an instant False, which saves work.
- One dict is enough: +1 for each letter in s, -1 for each letter in t. Everything should end at 0.

Key learning points
- Sorting both strings and comparing also works in O(n log n). It is the easiest version to write if I blank in an interview.
- collections.Counter(s) == Counter(t) is the one-line version, but I should know how to do it by hand.
- With only lowercase a-z, a fixed array of 26 can replace the dict, giving O(1) space.
- Counting frequencies with a hashmap comes back in Group Anagrams, Top K Frequent and the sliding window problems.

Time: O(n)   Space: O(1) since at most 26 different keys
"""


#my code
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Can't be an anagram if one string has more letters
        if len(s) != len(t):
            return False

        count = {}
        for i in range(len(s)):
            # s adds to the count, t takes away from it
            count[s[i]] = count.get(s[i], 0) + 1
            count[t[i]] = count.get(t[i], 0) - 1

        # If every letter cancelled out, the counts matched
        return all(c == 0 for c in count.values())


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.isAnagram("anagram", "nagaram") is True
    assert sol.isAnagram("rat", "car") is False
    # My own extra edge cases
    assert sol.isAnagram("a", "ab") is False
    assert sol.isAnagram("aacc", "ccac") is False
    print("all good")
