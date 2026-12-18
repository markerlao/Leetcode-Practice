"""
4. Median of Two Sorted Arrays  (Hard)  -  Binary Search
https://leetcode.com/problems/median-of-two-sorted-arrays/

The problem: Given two sorted lists, return the median of all their numbers combined.
It has to run in O(log(m + n)) time, so I cannot just merge them.

TLDR
- The median splits the combined numbers into a left half and a right half of equal size.
- I binary search how many numbers the shorter list gives to the left half. The longer list gives the rest.
- A split is right when every number on the left is <= every number on the right. Then the median sits at the border.

Key learning points
- Brute force merges both lists like in merge sort and picks the middle, which is O(m + n). Simple, but too slow for the requirement.
- The trick is to binary search a split position, not a value. Only the cross pairs need checking, since each list is already sorted on its own.
- Searching the shorter list keeps it O(log(min(m, n))) and makes sure the longer list's split index never goes out of range.
- Edge cases: one list empty, or a split at the very start or end of a list. Using -infinity and +infinity for the missing sides handles all of them.
- Binary searching "how many to take from each side" comes back in Kth Smallest Element of Two Sorted Arrays.

Time: O(log(min(m, n)))   Space: O(1)
"""


#my code
class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        # Always binary search the shorter list, so the other split index stays in range
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        short_len = len(nums1)
        long_len = len(nums2)
        total = short_len + long_len
        # How many numbers belong in the left half. With an odd total, the left half gets the extra one.
        half = (total + 1) // 2

        # Search how many numbers nums1 puts in the left half, from 0 up to all of them
        low = 0
        high = short_len

        while low <= high:
            cut1 = (low + high) // 2  # Numbers taken from nums1
            cut2 = half - cut1        # The rest of the left half comes from nums2

            # The numbers on each side of both cuts. A missing side counts as -inf or +inf.
            if cut1 > 0:
                left1 = nums1[cut1 - 1]
            else:
                left1 = float("-inf")
            if cut1 < short_len:
                right1 = nums1[cut1]
            else:
                right1 = float("inf")
            if cut2 > 0:
                left2 = nums2[cut2 - 1]
            else:
                left2 = float("-inf")
            if cut2 < long_len:
                right2 = nums2[cut2]
            else:
                right2 = float("inf")

            if left1 <= right2 and left2 <= right1:
                # Everything on the left is <= everything on the right, so this split is correct
                if total % 2 == 1:
                    # Odd total: the left half has the extra number, and it is the median
                    return float(max(left1, left2))
                return (max(left1, left2) + min(right1, right2)) / 2
            elif left1 > right2:
                # nums1 gave too many big numbers to the left, so take fewer from it
                high = cut1 - 1
            else:
                # nums2 gave too many big numbers to the left, so take more from nums1
                low = cut1 + 1

        return 0.0  # Never reached when both inputs are sorted


if __name__ == "__main__":
    s = Solution()
    # Examples from the LeetCode problem
    assert s.findMedianSortedArrays([1, 3], [2]) == 2.0
    assert s.findMedianSortedArrays([1, 2], [3, 4]) == 2.5
    # My own extra edge cases
    assert s.findMedianSortedArrays([], [1]) == 1.0
    assert s.findMedianSortedArrays([1, 2, 3], [4, 5, 6, 7]) == 4.0
    assert s.findMedianSortedArrays([5, 6], [1, 2, 3, 4]) == 3.5
    print("all good")
