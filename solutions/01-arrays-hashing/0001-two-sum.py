"""
1. Two Sum  (Easy)  -  Arrays & Hashing
https://leetcode.com/problems/two-sum/

The problem: given nums and a target, return the indices of the two numbers that add up to target.
There's always exactly one answer and you can't use the same element twice.

TLDR
- for each number, the one I need is target - num. so the question becomes "have I seen that before?"
- hashmap of value -> index. check for the complement FIRST, then store the current number
- one pass, the answer pops out as soon as we reach the second number of the pair

Key learning points
- brute force = two nested loops checking every pair, O(n^2)
- sort + two pointers is O(n log n) but sorting messes up the original indices, which is what we return
- storing after checking is what stops a number pairing with itself (e.g. target 6, num 3)
- "a + b = target" -> "look up target - a" is THE hashmap trick. 3Sum, 4Sum, subarray sum = k all build on it

Time: O(n)   Space: O(n)
"""
from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prev = {}  # value -> index, for everything we've walked past

        for i, n in enumerate(nums):
            diff = target - n
            # the partner we need is already in the map
            if diff in prev:
                return [prev[diff], i]
            prev[n] = i

        return []  # problem says this never happens, but just in case


if __name__ == "__main__":
    s = Solution()
    assert s.twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert s.twoSum([3, 2, 4], 6) == [1, 2]
    assert s.twoSum([3, 3], 6) == [0, 1]
    assert s.twoSum([-1, -2, -3, -4, -5], -8) == [2, 4]
    print("all good")


# My reflection (after trying it myself on LC):
#
