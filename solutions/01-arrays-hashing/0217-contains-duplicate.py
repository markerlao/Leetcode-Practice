"""
217. Contains Duplicate  (Easy)  -  Arrays & Hashing
https://leetcode.com/problems/contains-duplicate/

The problem: given a list of ints, return True if any number shows up more than once.

TLDR
- "have I seen this before?" -> hash set. lookup + insert are both O(1) on average
- check BEFORE adding, otherwise every number "matches" itself
- can return early the moment we hit a dupe, no need to scan the rest

Key learning points
- brute force is comparing every pair -> O(n^2). sorting first gets O(n log n) since dupes end up next to each other
- set trades O(n) extra memory for O(n) time. this time vs space tradeoff comes up in like every array question
- one liner works too: len(set(nums)) != len(nums), but it always builds the whole set (no early exit)

Time: O(n)   Space: O(n)
"""
from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen = set()

        for n in nums:
            # already in the set -> we've seen this number before
            if n in seen:
                return True
            seen.add(n)

        # made it through the whole list, everything was unique
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.containsDuplicate([1, 2, 3, 1]) is True
    assert s.containsDuplicate([1, 2, 3, 4]) is False
    assert s.containsDuplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) is True
    assert s.containsDuplicate([7]) is False
    print("all good")


# My reflection (after trying it myself on LC):
#
