"""
239. Sliding Window Maximum  (Hard)  -  Sliding Window
https://leetcode.com/problems/sliding-window-maximum/

The problem: Given a list of numbers and a window size k, slide the window from left to right one
step at a time and return the largest number inside the window at every position.

TLDR
- Keep a deque of indices whose values are in decreasing order. The front is always the current max.
- Before adding a new number, pop every smaller number off the back. They can never be the max again.
- Drop the front once its index falls out of the window, then read the answer from the front.

Key learning points
- Brute force takes the max of every window, which is O(n * k). A heap gets O(n log n) but needs lazy removal of stale entries.
- The monotonic deque is the trick. A smaller number to the left of a bigger one is useless, because the bigger one outlives it in every future window.
- Store indices, not values, so I can tell when the front has slid out of the window. Duplicates are fine since I only pop strictly smaller values.
- Each index is pushed and popped at most once, which is why it's O(n). The same monotonic idea powers Daily Temperatures and Largest Rectangle in Histogram.

Time: O(n)   Space: O(k) for the deque
"""

from collections import deque

#my code
class Solution:
    def maxSlidingWindow(self, nums, k):
        result = []
        # A double-ended queue, needed because I remove from both ends in O(1)
        window = deque()  # Holds indices, values decreasing from front to back

        for right in range(len(nums)):
            # Smaller values behind the new number can never be a max again
            while len(window) > 0 and nums[window[-1]] < nums[right]:
                window.pop()
            window.append(right)

            # The front index has slid out of the window on the left
            if window[0] <= right - k:
                window.popleft()

            # Only record once the first full window is formed
            if right >= k - 1:
                result.append(nums[window[0]])

        return result


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.maxSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert sol.maxSlidingWindow([1], 1) == [1]
    # My own extra edge cases
    assert sol.maxSlidingWindow([9, 8, 7, 6], 2) == [9, 8, 7]
    assert sol.maxSlidingWindow([4, 4, 4], 2) == [4, 4]
    assert sol.maxSlidingWindow([1, -1], 2) == [1]
    print("all good")
