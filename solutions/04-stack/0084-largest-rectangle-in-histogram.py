"""
84. Largest Rectangle in Histogram  (Hard)  -  Stack
https://leetcode.com/problems/largest-rectangle-in-histogram/

The problem: Given the heights of bars in a histogram, each one unit wide, find the area of the
biggest rectangle that fits entirely inside the bars.

TLDR
- Every bar's best rectangle uses its own height and stretches left and right until a shorter bar blocks it.
- Keep a stack of (start index, height) with heights rising from bottom to top. A taller bar can never block a shorter one.
- When a shorter bar arrives, pop every taller bar, work out its area up to here, and let the new bar start where the last popped bar started.

Key learning points
- Brute force tries every pair of left and right edges and takes the minimum height between them, which is O(n^2).
- The monotonic stack is the trick. Each bar is pushed once and popped once, so the whole thing is O(n).
- The new bar inherits the start index of the bars it pops, because it is shorter than them and can extend back over them.
- Bars still on the stack at the end were never blocked on the right, so they stretch to the end. Maximal Rectangle (85) runs this on every row of a grid.

Time: O(n)   Space: O(n) for the stack in the worst case (heights only rising)
"""

#my code
class Solution:
    def largestRectangleArea(self, heights):
        best = 0
        stack = []  # Pairs of [start index, height], heights rising from bottom to top

        for i in range(len(heights)):
            start = i
            # Today's bar is shorter, so every taller bar on top can't stretch any further right
            while len(stack) > 0 and stack[-1][1] > heights[i]:
                top = stack.pop()
                top_start = top[0]
                top_height = top[1]
                area = top_height * (i - top_start)
                if area > best:
                    best = area
                # The shorter bar can reach back to where the popped bar started
                start = top_start
            stack.append([start, heights[i]])

        # Bars left over were never blocked, so they stretch all the way to the end
        for pair in stack:
            area = pair[1] * (len(heights) - pair[0])
            if area > best:
                best = area

        return best


if __name__ == "__main__":
    s = Solution()
    # Examples from the LeetCode problem
    assert s.largestRectangleArea([2, 1, 5, 6, 2, 3]) == 10
    assert s.largestRectangleArea([2, 4]) == 4
    # My own extra edge cases
    assert s.largestRectangleArea([5]) == 5
    assert s.largestRectangleArea([3, 3, 3, 3]) == 12
    assert s.largestRectangleArea([0, 9, 0]) == 9
    print("all good")
