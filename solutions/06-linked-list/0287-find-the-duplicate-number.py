"""
287. Find the Duplicate Number  (Medium)  -  Linked List
https://leetcode.com/problems/find-the-duplicate-number/

The problem: An array holds n + 1 numbers, each between 1 and n, so at least one value repeats.
Exactly one value is repeated (possibly many times). Find it without changing the array and using
only O(1) extra space.

TLDR
- Treat each index as a node and nums[i] as a pointer to the next node. The duplicate value is a
  node with two arrows pointing into it, which creates a cycle.
- Phase 1: run Floyd's slow and fast pointers until they meet somewhere inside the cycle.
- Phase 2: start a new pointer at 0 and move it and slow one step at a time. Where they meet is the
  start of the cycle, which is the duplicate.

Key learning points
- A set finds it in O(n) time but uses O(n) space. Sorting uses O(1) space but changes the array.
  Both break the rules, which is the hint that a cleverer trick is needed.
- Index 0 is never pointed at (values are 1 to n), so starting at 0 always walks into the cycle
  rather than starting inside it.
- Why phase 2 works: the distance from the start to the cycle entrance equals the distance from
  the meeting point forward to the entrance (modulo the cycle length). I should remember this, not
  just the code.
- This is the same Floyd's algorithm as Linked List Cycle II. Binary search on the value range
  (count how many numbers are <= mid) is another O(1) space answer, but it is O(n log n).

Time: O(n)   Space: O(1)
"""

#my code
class Solution:
    def findDuplicate(self, nums):
        # Phase 1: find a meeting point inside the cycle
        slow = 0
        fast = 0
        while True:
            slow = nums[slow]  # One step
            fast = nums[nums[fast]]  # Two steps
            if slow == fast:
                break

        # Phase 2: find the entrance of the cycle
        # Both pointers are the same distance from the entrance, so they meet exactly there
        finder = 0
        while finder != slow:
            finder = nums[finder]
            slow = nums[slow]

        # The entrance is the value two different indices point to, which is the duplicate
        return finder


if __name__ == "__main__":
    s = Solution()
    # Examples from the LeetCode problem
    assert s.findDuplicate([1, 3, 4, 2, 2]) == 2
    assert s.findDuplicate([3, 1, 3, 4, 2]) == 3
    assert s.findDuplicate([3, 3, 3, 3, 3]) == 3
    # My own extra edge cases
    assert s.findDuplicate([1, 1]) == 1
    assert s.findDuplicate([2, 5, 9, 6, 9, 3, 8, 9, 7, 1]) == 9
    print("all good")
