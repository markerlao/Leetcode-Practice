"""
167. Two Sum II - Input Array Is Sorted  (Medium)  -  Two Pointers
https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

The problem: Given a list of numbers already sorted in increasing order and a target, return the
1-indexed positions of the two numbers that add up to the target. There is exactly one answer, and
I'm only allowed constant extra space.

TLDR
- Start one pointer at the smallest number and one at the largest.
- If the sum is too small, move the left pointer right to make it bigger. If it's too big, move the right pointer left.
- Stop when the sum hits the target and return both positions plus 1.

Key learning points
- The hashmap from Two Sum still works in O(n) time, but it uses O(n) space, and this problem asks for O(1).
- Brute force over every pair is O(n^2). The sorted order is what makes the two pointer trick safe.
- Each move throws away a number that can't be in any answer, which is why I never miss the pair.
- The answer is 1-indexed, so add 1 to both indices. 3Sum reuses this exact loop after sorting the input.

Time: O(n)   Space: O(1)
"""

#my code
class Solution:
    def twoSum(self, numbers, target):
        left = 0
        right = len(numbers) - 1

        while left < right:
            total = numbers[left] + numbers[right]

            if total == target:
                # LeetCode wants positions starting from 1
                return [left + 1, right + 1]
            elif total < target:
                # Too small, so I need a bigger left number
                left += 1
            else:
                # Too big, so I need a smaller right number
                right -= 1

        return []  # Problem says this never happens, but just in case


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.twoSum([2, 7, 11, 15], 9) == [1, 2]
    assert sol.twoSum([2, 3, 4], 6) == [1, 3]
    assert sol.twoSum([-1, 0], -1) == [1, 2]
    # My own extra edge cases
    assert sol.twoSum([1, 2, 3, 4, 4, 9], 8) == [4, 5]
    assert sol.twoSum([-5, -3, 0, 2, 8], 3) == [1, 5]
    print("all good")
