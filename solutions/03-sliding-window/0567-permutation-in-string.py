"""
567. Permutation in String  (Medium)  -  Sliding Window
https://leetcode.com/problems/permutation-in-string/

The problem: Given two strings s1 and s2, return True if some rearrangement of s1 appears as a
continuous piece of s2.

TLDR
- A rearrangement of s1 is just a run of len(s1) characters with exactly the same letter counts.
- Slide a window of fixed size len(s1) across s2, keeping letter counts for the window.
- Track how many of the 26 letters have matching counts. If all 26 match, I've found it.

Key learning points
- Brute force generates every permutation of s1, which is O(n!) and hopeless.
- Comparing two 26-length count lists at every step is O(26 * n), which is also fine. The matches counter just makes each step O(1).
- The window has a fixed size, so each step adds one letter on the right and removes one on the left. If s1 is longer than s2, it's False straight away.
- Same counting idea as Valid Anagram. Find All Anagrams in a String is almost the same problem, and Minimum Window Substring is the harder version.

Time: O(n) where n is len(s2)   Space: O(1) since the lists always have 26 slots
"""

#my code
class Solution:
    def checkInclusion(self, s1, s2):
        # The window can't fit a permutation of a longer string
        if len(s1) > len(s2):
            return False

        # Letter counts for s1 and for the current window in s2, one slot per letter a-z
        s1_count = [0] * 26
        window_count = [0] * 26
        for i in range(len(s1)):
            s1_count[ord(s1[i]) - ord("a")] += 1
            window_count[ord(s2[i]) - ord("a")] += 1

        # How many of the 26 letters currently have the same count in both
        matches = 0
        for i in range(26):
            if s1_count[i] == window_count[i]:
                matches += 1

        left = 0
        for right in range(len(s1), len(s2)):
            if matches == 26:
                return True

            # Add the new letter on the right
            index = ord(s2[right]) - ord("a")
            window_count[index] += 1
            if window_count[index] == s1_count[index]:
                matches += 1
            elif window_count[index] == s1_count[index] + 1:
                # It was matching before this letter came in, now it's one too many
                matches -= 1

            # Remove the old letter on the left
            index = ord(s2[left]) - ord("a")
            window_count[index] -= 1
            if window_count[index] == s1_count[index]:
                matches += 1
            elif window_count[index] == s1_count[index] - 1:
                # It was matching before this letter left, now it's one short
                matches -= 1
            left += 1

        # The last window is never checked inside the loop
        return matches == 26


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.checkInclusion("ab", "eidbaooo") is True
    assert sol.checkInclusion("ab", "eidboaoo") is False
    # My own extra edge cases
    assert sol.checkInclusion("abc", "ab") is False
    assert sol.checkInclusion("adc", "dcda") is True
    assert sol.checkInclusion("a", "a") is True
    print("all good")
