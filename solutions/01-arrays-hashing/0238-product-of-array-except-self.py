"""
238. Product of Array Except Self  (Medium)  -  Arrays & Hashing
https://leetcode.com/problems/product-of-array-except-self/

The problem: Given a list of numbers, return a new list where each position holds the product of
every other number in the list. It has to run in O(n) and I'm not allowed to use division.

TLDR
- The answer at i is (product of everything to the left of i) times (product of everything to the right of i).
- First pass left to right: store the running product of everything before i in the answer list.
- Second pass right to left: multiply each answer by the running product of everything after i.

Key learning points
- Brute force multiplies everything except i for every i, which is O(n^2).
- Total product divided by nums[i] would be O(n), but division is banned and it breaks on zeros anyway.
- Prefix and suffix products are the trick. Building the prefix into the output and keeping the suffix in one variable gives O(1) extra space.
- The same prefix/suffix idea comes back in Trapping Rain Water, and prefix sums in Subarray Sum Equals K.

Time: O(n)   Space: O(1) extra, since the output list doesn't count
"""

#my code
class Solution:
    def productExceptSelf(self, nums):
        n = len(nums)

        # answer[i] starts as the product of everything to the left of i
        answer = []
        for i in range(n):
            answer.append(1)

        prefix = 1  # Nothing to the left of index 0, so start at 1
        for i in range(n):
            answer[i] = prefix
            prefix = prefix * nums[i]

        # Now multiply in the product of everything to the right of i
        suffix = 1  # Nothing to the right of the last index
        for i in range(n - 1, -1, -1):
            answer[i] = answer[i] * suffix
            suffix = suffix * nums[i]

        return answer


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.productExceptSelf([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert sol.productExceptSelf([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    # My own extra edge cases
    assert sol.productExceptSelf([5, 7]) == [7, 5]
    assert sol.productExceptSelf([0, 0, 2]) == [0, 0, 0]
    print("all good")
