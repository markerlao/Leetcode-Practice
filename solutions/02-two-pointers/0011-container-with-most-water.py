"""
11. Container With Most Water  (Medium)  -  Two Pointers
https://leetcode.com/problems/container-with-most-water/

The problem: Given a list of wall heights standing in a row, pick two walls that, together with
the ground, hold the most water. Return that amount of water.

TLDR
- The water held is the width between the two walls times the shorter wall.
- Start with the widest pair: one pointer at each end. Work out the area, keep the best.
- Always move the pointer at the shorter wall inwards, because the shorter wall is what limits the area.

Key learning points
- Brute force checks every pair of walls, which is O(n^2). Two pointers does it in one pass.
- Moving the taller wall can never help. The width shrinks and the height is still capped by the shorter wall.
- If both walls are the same height, moving either one is fine.
- Don't mix this up with Trapping Rain Water, which also uses two pointers but counts water above every bar.

Time: O(n)   Space: O(1)
"""

#my code
class Solution:
    def maxArea(self, height):
        left = 0
        right = len(height) - 1
        best = 0

        while left < right:
            width = right - left

            # The shorter wall decides how high the water can go
            if height[left] < height[right]:
                shorter = height[left]
            else:
                shorter = height[right]

            area = width * shorter
            if area > best:
                best = area

            # Move the shorter wall, since keeping it can only give smaller areas from now on
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return best


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert sol.maxArea([1, 1]) == 1
    # My own extra edge cases
    assert sol.maxArea([0, 0, 0]) == 0
    assert sol.maxArea([1, 2, 4, 3]) == 4
    assert sol.maxArea([5, 1, 1, 1, 5]) == 20
    print("all good")
