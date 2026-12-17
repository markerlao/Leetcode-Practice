"""
33. Search in Rotated Sorted Array  (Medium)  -  Binary Search
https://leetcode.com/problems/search-in-rotated-sorted-array/

The problem: A sorted list of unique numbers may have been rotated, so its front part could now sit at
the back. Return the index of target, or -1 if it is not there, in O(log n) time.

TLDR
- Wherever I cut a rotated list, at least one half is still properly sorted.
- Compare nums[left] with nums[mid] to find out which half is the sorted one.
- The sorted half has known ends, so I can check if target is inside it. If not, I search the other half.

Key learning points
- Brute force scans the whole list in O(n). nums.index(target) is the built-in version, but it is also O(n).
- I can only trust a range check on the sorted half. The other half contains the drop, so its ends tell me nothing.
- Use nums[left] <= nums[mid], with the equals sign. When two numbers are left, mid is the same as left, and that one-number half counts as sorted.
- Another way is to find the minimum first (problem 153), then run a normal binary search on the correct run. It is also O(log n), but takes two searches.
- Search in Rotated Sorted Array II (problem 81) allows duplicates, which can hide which half is sorted.

Time: O(log n)   Space: O(1)
"""


#my code
class Solution:
    def search(self, nums, target):
        left = 0
        right = len(nums) - 1

        # Use <= so that a range with only one number still gets checked
        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:
                # The left half is sorted, so its ends tell us if target is inside
                if nums[left] <= target and target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                # The drop is in the left half, so the right half must be sorted
                if nums[mid] < target and target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        # The range is empty, so target is not in the list
        return -1


if __name__ == "__main__":
    s = Solution()
    # Examples from the LeetCode problem
    assert s.search([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert s.search([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert s.search([1], 0) == -1
    # My own extra edge cases
    assert s.search([3, 1], 1) == 1
    assert s.search([1, 2, 3, 4, 5], 5) == 4
    assert s.search([5, 1, 2, 3, 4], 5) == 0
    print("all good")
