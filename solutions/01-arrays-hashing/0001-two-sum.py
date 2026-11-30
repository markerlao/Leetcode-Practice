"""
1. Two Sum  (Easy)  -  Arrays & Hashing
https://leetcode.com/problems/two-sum/

The problem: Given a list of numbers and a target, return the indices of the two numbers that add
up to the target. There is always exactly one answer, and the same element cannot be used twice.

TLDR
- For each number, the partner I need is target - num. The question becomes "Have I seen it before?"
- Keep a hashmap of value -> index. Check for the partner first, then store the current number.
- One pass is enough. The answer appears as soon as I reach the second number of the pair.

Key learning points
- Brute force checks every pair with two nested loops, which is O(n^2).
- Sorting with two pointers gets O(n log n), but sorting scrambles the indices, and the indices are the answer.
- Storing after checking is what stops a number pairing with itself (e.g. target 6, num 3).
- Turning "a + b = target" into "look up target - a" is the key hashmap trick. 3Sum and Subarray Sum Equals K build on it.

Time: O(n)   Space: O(n)
"""
from typing import List


#my code
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prev = {}  # Value -> index, for everything we've walked past

        for i, n in enumerate(nums):
            diff = target - n
            # The partner we need is already in the map
            if diff in prev:
                return [prev[diff], i]
            prev[n] = i

        return []  # Problem says this never happens, but just in case


if __name__ == "__main__":
    s = Solution()
    # Examples from the LeetCode problem
    assert s.twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert s.twoSum([3, 2, 4], 6) == [1, 2]
    assert s.twoSum([3, 3], 6) == [0, 1]
    # My own extra edge cases
    assert s.twoSum([-1, -2, -3, -4, -5], -8) == [2, 4]
    print("all good")
