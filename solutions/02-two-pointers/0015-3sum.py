"""
15. 3Sum  (Medium)  -  Two Pointers
https://leetcode.com/problems/3sum/

The problem: Given a list of numbers, return every group of three numbers (at different positions)
that adds up to 0. Each group should only appear once in the answer, even if the numbers repeat.

TLDR
- Sort the list first. Then fix one number and look for two more that add up to minus that number.
- The search for the other two is exactly Two Sum II: one pointer at each end, moving inwards.
- Skip any number that equals the one before it, so the same triplet never gets added twice.

Key learning points
- Brute force tries every triple with three nested loops, which is O(n^3). Sorting plus two pointers brings it to O(n^2).
- Removing duplicates is the hard part. I skip repeats for the fixed number, and after a match I skip repeats on the left pointer too.
- If the fixed number is above 0, everything after it is also above 0, so I can stop early.
- 3Sum Closest and 4Sum use the same "sort, fix one, two pointers on the rest" pattern.

Time: O(n^2)   Space: O(1) extra, not counting the output (the sort may use O(n) depending on the language)
"""

#my code
class Solution:
    def threeSum(self, nums):
        # Sorting lets me use two pointers and makes duplicates sit next to each other
        nums.sort()
        result = []

        for i in range(len(nums)):
            # Everything from here on is positive, so nothing can add up to 0
            if nums[i] > 0:
                break

            # Same fixed number as last time would only give the same triplets again
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # Now it's Two Sum II on the rest of the list, looking for -nums[i]
            left = i + 1
            right = len(nums) - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total < 0:
                    # Too small, so I need a bigger left number
                    left += 1
                elif total > 0:
                    # Too big, so I need a smaller right number
                    right -= 1
                else:
                    result.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    # Skip left numbers I've already used with this fixed number
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

        return result


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.threeSum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert sol.threeSum([0, 1, 1]) == []
    assert sol.threeSum([0, 0, 0]) == [[0, 0, 0]]
    # My own extra edge cases
    assert sol.threeSum([0, 0, 0, 0, 0]) == [[0, 0, 0]]
    assert sol.threeSum([-2, 0, 0, 2, 2]) == [[-2, 0, 2]]
    assert sol.threeSum([1, 2]) == []
    print("all good")
