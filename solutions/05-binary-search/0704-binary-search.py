"""
704. Binary Search  (Easy)  -  Binary Search
https://leetcode.com/problems/binary-search/

The problem: Given a list of distinct numbers in ascending order and a target, return the index of
the target, or -1 if it isn't there. The solution has to run in O(log n).

TLDR
- Keep two pointers, left and right, around the part of the list where the target could still be.
- Look at the middle number. Because the list is sorted, one comparison rules out half of what's left.
- Stop when I find the target, or when left passes right, which means there is nothing left to check.

Key learning points
- Brute force checks every number in O(n). It works on any list, so it wastes the fact that this one is sorted.
- The loop needs left <= right, not left < right. Otherwise a range with one number left never gets checked.
- Move to middle + 1 or middle - 1, never just middle. Middle is already ruled out, and keeping it can loop forever.
- This template comes back in Search a 2D Matrix, Koko Eating Bananas and Search in Rotated Sorted Array.

Time: O(log n)   Space: O(1)
"""

#my code
class Solution:
    def search(self, nums, target):
        # The target can be anywhere at the start, so cover the whole list
        left = 0
        right = len(nums) - 1

        # Use <= so that a range with a single number still gets checked
        while left <= right:
            middle = (left + right) // 2

            if nums[middle] == target:
                return middle
            elif nums[middle] < target:
                # Middle is too small, so everything to its left is too small as well
                left = middle + 1
            else:
                # Middle is too big, so everything to its right is too big as well
                right = middle - 1

        # The range is empty, so the target was never in the list
        return -1


if __name__ == "__main__":
    s = Solution()
    # Examples from the LeetCode problem
    assert s.search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert s.search([-1, 0, 3, 5, 9, 12], 2) == -1
    # My own extra edge cases
    assert s.search([5], 5) == 0
    assert s.search([1, 2], 2) == 1
    assert s.search([1, 2, 3], 10) == -1
    print("all good")
