"""
42. Trapping Rain Water  (Hard)  -  Two Pointers
https://leetcode.com/problems/trapping-rain-water/

The problem: Given a list of bar heights (each bar is 1 wide), work out how much rain water gets
stuck between the bars after it rains.

TLDR
- The water above one bar is min(tallest bar on its left, tallest bar on its right) minus its own height.
- Use two pointers from both ends, and keep track of the tallest bar seen so far from each side.
- Move the side with the smaller max. That side's water level is already decided, so add it and step inwards.

Key learning points
- Brute force scans left and right for every bar to find the two maxes, which is O(n^2).
- Prefix max and suffix max arrays get it to O(n) time, but they cost O(n) extra space.
- The two pointer trick: if leftMax < rightMax, the right side has a wall at least as tall somewhere, so leftMax alone sets the level for the left bar.
- Edge cases: fewer than 3 bars, or heights that only go up or only go down, trap nothing. Largest Rectangle in Histogram is the other classic "bars" problem, solved with a monotonic stack.

Time: O(n)   Space: O(1)
"""

#my code
class Solution:
    def trap(self, height):
        left = 0
        right = len(height) - 1
        left_max = 0   # Tallest bar seen so far from the left
        right_max = 0  # Tallest bar seen so far from the right
        water = 0

        while left < right:
            # Update the tallest bar seen on each side
            if height[left] > left_max:
                left_max = height[left]
            if height[right] > right_max:
                right_max = height[right]

            # The smaller max is the limit, so that side's water level is already known
            if left_max < right_max:
                # Can't go negative, because left_max includes this bar itself
                water += left_max - height[left]
                left += 1
            else:
                water += right_max - height[right]
                right -= 1

        return water


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert sol.trap([4, 2, 0, 3, 2, 5]) == 9
    # My own extra edge cases
    assert sol.trap([5]) == 0
    assert sol.trap([1, 2, 3, 4]) == 0
    assert sol.trap([3, 0, 3]) == 3
    print("all good")
