"""
242. Valid Anagram  (Easy)  -  Arrays & Hashing
https://leetcode.com/problems/valid-anagram/

The problem: given two strings s and t, return True if t uses exactly the same letters as s
(same letters, same counts, any order).

TLDR
- anagram = same character COUNTS. so count chars in both and compare
- different lengths -> instantly False, saves work
- one dict: +1 for each char in s, -1 for each char in t, everything should end at 0

Key learning points
- sorting both strings and comparing also works (O(n log n)), easiest to write in an interview if you blank
- python's collections.Counter(s) == Counter(t) is the 1 line version, but know how to do it by hand
- only lowercase a-z? you can use a fixed array of 26 instead of a dict -> O(1) space
- this "count frequencies with a hashmap" pattern comes back in group anagrams, top k frequent, sliding window stuff

Time: O(n)   Space: O(1) since at most 26 different keys
"""


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # can't be an anagram if one string has more letters
        if len(s) != len(t):
            return False

        count = {}
        for i in range(len(s)):
            # s adds to the count, t takes away from it
            count[s[i]] = count.get(s[i], 0) + 1
            count[t[i]] = count.get(t[i], 0) - 1

        # if every letter cancelled out, the counts matched
        return all(c == 0 for c in count.values())


if __name__ == "__main__":
    sol = Solution()
    assert sol.isAnagram("anagram", "nagaram") is True
    assert sol.isAnagram("rat", "car") is False
    assert sol.isAnagram("a", "ab") is False
    assert sol.isAnagram("aacc", "ccac") is False
    print("all good")


# My reflection (after trying it myself on LC):
#
