"""
242. Valid Anagram  (Easy)  -  Arrays & Hashing
https://leetcode.com/problems/valid-anagram/

The problem: Given two strings s and t, return True if t uses exactly the same letters as s
(same letters, same counts, any order).

TLDR
- An anagram means the same character counts, so I count the letters in both and compare.
- Different lengths mean an instant False, which saves work.
- Count the letters of s in a dict, then use them up with t. If a letter runs out, it's not an anagram.

Key learning points
- Sorting both strings and comparing also works in O(n log n). It is the easiest version to write if I blank in an interview.
- collections.Counter(s) == Counter(t) is the one-line version, but I should know how to do it by hand.
- With only lowercase a-z, a fixed array of 26 can replace the dict, giving O(1) space.
- Counting frequencies with a hashmap comes back in Group Anagrams, Top K Frequent and the sliding window problems.

Time: O(n)   Space: O(1) since at most 26 different keys
"""


#my code
class Solution:
    def isAnagram(self, s, t):
        # Can't be an anagram if one string has more letters
        if len(s) != len(t):
            return False

        # Count how many times each letter appears in s
        count = {}
        for c in s:
            if c in count:
                count[c] += 1
            else:
                count[c] = 1

        # Use up the letters with t
        for c in t:
            # t has a letter s doesn't have, or has too many of it
            if c not in count or count[c] == 0:
                return False
            count[c] -= 1

        # Same length and nothing ran out, so the counts match exactly
        return True


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.isAnagram("anagram", "nagaram") is True
    assert sol.isAnagram("rat", "car") is False
    # My own extra edge cases
    assert sol.isAnagram("a", "ab") is False
    assert sol.isAnagram("aacc", "ccac") is False
    print("all good")
