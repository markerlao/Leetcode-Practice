"""
153. Find Minimum in Rotated Sorted Array  (Medium)  -  Binary Search
https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/

The problem: A sorted list of unique numbers has been rotated, so some of its front part may now sit at
the back. Return the smallest number, in O(log n) time.

TLDR
- A rotated list is two sorted runs, and the minimum is the first number of the second run.
- Compare the middle number with the rightmost number to see which run the middle is in.
- If nums[mid] > nums[right], the minimum is to the right of mid. Otherwise it is at mid or to its left.

Key learning points
- Brute force scans the whole list in O(n). min(nums) does the same thing in one line, but it misses the O(log n) requirement.
- Compare with the right end, not the left. If the list is not rotated at all, comparing with the left end points the wrong way.
- Use right = mid, not mid - 1, because mid itself could be the minimum.
- This only works because the numbers are unique. Duplicates (problem 154) can make nums[mid] equal nums[right], which tells me nothing.
- Search in Rotated Sorted Array uses the same idea of working out which run mid is in.

Time: O(log n)   Space: O(1)
"""


#my code
class Solution:
    def findMin(self, nums):
        left = 0
        right = len(nums) - 1

        # Keep shrinking until only one number is left, which must be the minimum
        while left < right:
            mid = (left + right) // 2

            if nums[mid] > nums[right]:
                # The drop happens somewhere after mid, so mid can't be the minimum
                left = mid + 1
            else:
                # mid to right is sorted, so nothing after mid can be smaller
                # Keep mid in the range, because it could be the minimum
                right = mid

        return nums[left]


if __name__ == "__main__":
    s = Solution()
    # Examples from the LeetCode problem
    assert s.findMin([3, 4, 5, 1, 2]) == 1
    assert s.findMin([4, 5, 6, 7, 0, 1, 2]) == 0
    assert s.findMin([11, 13, 15, 17]) == 11
    # My own extra edge cases
    assert s.findMin([1]) == 1
    assert s.findMin([2, 1]) == 1
    assert s.findMin([2, 3, 4, 5, 1]) == 1
    print("all good")
