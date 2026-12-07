"""
3. Longest Substring Without Repeating Characters  (Medium)  -  Sliding Window
https://leetcode.com/problems/longest-substring-without-repeating-characters/

The problem: Given a string s, find the length of the longest run of consecutive characters
where no character appears twice.

TLDR
- Keep a window [left, right] that never contains a repeat, and a set of the characters inside it.
- Move right one step at a time. If the new character is already in the window, shrink from the left until it isn't.
- After each step the window is valid, so compare its size with the best so far.

Key learning points
- Brute force checks every substring for repeats, which is O(n^2) or worse.
- Each character enters the window once and leaves at most once, so the whole thing is O(n) even with the inner while loop.
- A dict of each character's last index lets left jump straight past the repeat instead of stepping, but the set version is easier to get right.
- The empty string gives 0, and spaces or symbols count as characters too.
- The "grow right, shrink left until valid" template comes back in Longest Repeating Character Replacement and Minimum Window Substring.

Time: O(n)   Space: O(k) where k is the number of different characters
"""

#my code
class Solution:
    def lengthOfLongestSubstring(self, s):
        in_window = set()  # Characters currently inside the window
        left = 0
        longest = 0

        for right in range(len(s)):
            # The new character is a repeat, so drop characters from the left until it's gone
            while s[right] in in_window:
                in_window.remove(s[left])
                left += 1

            in_window.add(s[right])

            # The window has no repeats now, so check its size
            window_size = right - left + 1
            if window_size > longest:
                longest = window_size

        return longest


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.lengthOfLongestSubstring("abcabcbb") == 3
    assert sol.lengthOfLongestSubstring("bbbbb") == 1
    assert sol.lengthOfLongestSubstring("pwwkew") == 3
    # My own extra edge cases
    assert sol.lengthOfLongestSubstring("") == 0
    assert sol.lengthOfLongestSubstring("abba") == 2
    assert sol.lengthOfLongestSubstring("a b!a") == 4
    print("all good")
