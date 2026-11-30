"""
217. Contains Duplicate  (Easy)  -  Arrays & Hashing
https://leetcode.com/problems/contains-duplicate/

The problem: Given a list of integers, return True if any number appears more than once.

TLDR
- "Have I seen this before?" calls for a hash set. Lookup and insert are both O(1) on average.
- Check before adding, otherwise every number "matches" itself.
- Return as soon as a duplicate turns up. There is no need to scan the rest.

Key learning points
- Brute force compares every pair, which is O(n^2). Sorting first gets O(n log n), since duplicates end up side by side.
- The set trades O(n) extra memory for O(n) time. This time vs space tradeoff comes up in almost every array question.
- len(set(nums)) != len(nums) works as a one-liner, but it always builds the whole set with no early exit.

Time: O(n)   Space: O(n)
"""
from typing import List


#my code
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen = set()

        for n in nums:
            # Already in the set -> we've seen this number before
            if n in seen:
                return True
            seen.add(n)

        # Made it through the whole list, everything was unique
        return False


if __name__ == "__main__":
    s = Solution()
    # Examples from the LeetCode problem
    assert s.containsDuplicate([1, 2, 3, 1]) is True
    assert s.containsDuplicate([1, 2, 3, 4]) is False
    assert s.containsDuplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) is True
    # My own extra edge cases
    assert s.containsDuplicate([7]) is False
    print("all good")
