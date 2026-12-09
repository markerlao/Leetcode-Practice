"""
76. Minimum Window Substring  (Hard)  -  Sliding Window
https://leetcode.com/problems/minimum-window-substring/

The problem: Given two strings s and t, return the shortest continuous piece of s that contains
every character of t, including repeats. If no such piece exists, return an empty string.

TLDR
- Grow the window to the right until it contains everything t needs.
- Then shrink from the left as far as possible while it still covers t, recording the smallest window seen.
- Track "have" vs "need": how many distinct letters of t currently have enough copies in the window.

Key learning points
- Brute force checks every substring and counts its letters, which is O(n^2) windows or worse.
- The have/need counter is the trick. It makes "does the window cover t?" an O(1) check instead of comparing two whole dicts.
- Only update "have" when a count hits the required number exactly, otherwise extra copies get counted twice. If t is longer than s, the answer is "" straight away.
- This is the harder version of Permutation in String. The same grow-then-shrink template solves Longest Substring Without Repeating Characters and Minimum Size Subarray Sum.

Time: O(n + m) where n is len(s) and m is len(t)   Space: O(1) since the dicts only hold letters
"""

#my code
class Solution:
    def minWindow(self, s, t):
        # A shorter s can never contain all of t
        if t == "" or len(t) > len(s):
            return ""

        # How many of each character t needs
        need_count = {}
        for c in t:
            if c in need_count:
                need_count[c] += 1
            else:
                need_count[c] = 1

        # How many of each needed character the current window holds
        window_count = {}
        # Distinct characters that currently have enough copies in the window
        have = 0
        need = len(need_count)

        # Best window found so far, stored as start index and length
        best_start = 0
        best_length = len(s) + 1

        left = 0
        for right in range(len(s)):
            c = s[right]
            # Only characters in t matter, everything else can be ignored
            if c in need_count:
                if c in window_count:
                    window_count[c] += 1
                else:
                    window_count[c] = 1
                # Count it once, at the exact moment it becomes enough
                if window_count[c] == need_count[c]:
                    have += 1

            # The window covers t, so shrink from the left to make it as small as possible
            while have == need:
                if right - left + 1 < best_length:
                    best_start = left
                    best_length = right - left + 1

                left_char = s[left]
                if left_char in need_count:
                    window_count[left_char] -= 1
                    # Dropping below the requirement breaks the window
                    if window_count[left_char] < need_count[left_char]:
                        have -= 1
                left += 1

        # The length never changed, so no window covered t
        if best_length == len(s) + 1:
            return ""
        return s[best_start:best_start + best_length]


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.minWindow("ADOBECODEBANC", "ABC") == "BANC"
    assert sol.minWindow("a", "a") == "a"
    assert sol.minWindow("a", "aa") == ""
    # My own extra edge cases
    assert sol.minWindow("aab", "aab") == "aab"
    assert sol.minWindow("abc", "d") == ""
    assert sol.minWindow("bba", "ab") == "ba"
    print("all good")
