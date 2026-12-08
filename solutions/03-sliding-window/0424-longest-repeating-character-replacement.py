"""
424. Longest Repeating Character Replacement  (Medium)  -  Sliding Window
https://leetcode.com/problems/longest-repeating-character-replacement/

The problem: Given a string s of uppercase letters and a number k, I can change up to k characters
to any other letter. Return the length of the longest stretch I can make where every letter is the same.

TLDR
- In any window, the cheapest plan is to keep the most common letter and replace everything else.
- So a window is valid when (window size - count of its most common letter) <= k.
- Grow the window to the right, and shrink from the left whenever it needs more than k replacements.

Key learning points
- Brute force tries every substring and counts its letters, which is O(n^2) at best.
- The trick is realising I never need to decide which letter to replace. Window size minus the top count is the number of replacements.
- max_count never has to go down when the window shrinks. A smaller max_count can never give a longer answer, so a stale value is harmless.
- Same "grow right, shrink left until valid" template as Longest Substring Without Repeating Characters. Minimum Window Substring uses it too.

Time: O(n)   Space: O(1) since at most 26 different keys
"""

#my code
class Solution:
    def characterReplacement(self, s, k):
        count = {}  # How many times each letter appears inside the window
        max_count = 0  # Highest count of any single letter seen in a window so far
        left = 0
        longest = 0

        for right in range(len(s)):
            # Add the new letter to the window
            letter = s[right]
            if letter in count:
                count[letter] += 1
            else:
                count[letter] = 1

            if count[letter] > max_count:
                max_count = count[letter]

            # Too many letters to replace, so drop one from the left
            while (right - left + 1) - max_count > k:
                count[s[left]] -= 1
                left += 1

            # The window is valid now, so check its size
            window_size = right - left + 1
            if window_size > longest:
                longest = window_size

        return longest


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.characterReplacement("ABAB", 2) == 4
    assert sol.characterReplacement("AABABBA", 1) == 4
    # My own extra edge cases
    assert sol.characterReplacement("A", 0) == 1
    assert sol.characterReplacement("ABCDE", 0) == 1
    assert sol.characterReplacement("AAAB", 5) == 4
    print("all good")
