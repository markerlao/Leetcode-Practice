"""
128. Longest Consecutive Sequence  (Medium)  -  Arrays & Hashing
https://leetcode.com/problems/longest-consecutive-sequence/

The problem: Given an unsorted list of numbers, return the length of the longest run of
consecutive values (like 1, 2, 3, 4) that can be made from them. It has to run in O(n).

TLDR
- Put every number in a set so "is x in the list?" is an O(1) check.
- A number only starts a run if num - 1 is not in the set. Everything else is the middle of someone else's run.
- From each start, count upwards while num + 1 is in the set, and keep the longest count.

Key learning points
- Sorting and scanning for runs works in O(n log n), but the problem asks for O(n).
- The trick is only counting from the start of a run. Each number then gets visited at most twice overall, so the nested while loop is still O(n).
- Loop over the set, not the original list. With lots of duplicates the list would recount the same run again and again.
- Empty input returns 0, and duplicates don't extend a run. The "set for O(1) lookups" idea is the same one from Contains Duplicate.

Time: O(n)   Space: O(n)
"""

#my code
class Solution:
    def longestConsecutive(self, nums):
        # A set gives O(1) lookups and drops the duplicates
        num_set = set()
        for num in nums:
            num_set.add(num)

        longest = 0
        for num in num_set:
            # Only start counting from the first number of a run
            if num - 1 in num_set:
                continue

            # Walk up the run one number at a time
            length = 1
            current = num
            while current + 1 in num_set:
                current += 1
                length += 1

            if length > longest:
                longest = length

        return longest


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.longestConsecutive([100, 4, 200, 1, 3, 2]) == 4
    assert sol.longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    assert sol.longestConsecutive([1, 0, 1, 2]) == 3
    # My own extra edge cases
    assert sol.longestConsecutive([]) == 0
    assert sol.longestConsecutive([5, 5, 5]) == 1
    assert sol.longestConsecutive([-2, -1, 0, 10]) == 3
    print("all good")
