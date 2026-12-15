"""
74. Search a 2D Matrix  (Medium)  -  Binary Search
https://leetcode.com/problems/search-a-2d-matrix/

The problem: Given a grid where every row is sorted and each row starts with a number bigger than the
last number of the row above, return True if the target is in the grid. It has to run in O(log(m * n)).

TLDR
- Reading the grid row by row gives one long sorted list, so I can run a normal binary search on it.
- I don't build that list. I search over positions 0 to rows * cols - 1 and convert each one to a cell.
- For any position, the row is position // cols and the column is position % cols.

Key learning points
- Brute force checks every cell in O(m * n). Binary searching every row is better at O(m log n), but still not enough.
- Copying the grid into a flat list would already cost O(m * n), which defeats the point of binary search.
- Divide by the number of columns, not rows, because each full row uses up cols positions.
- Binary search for the right row and then inside that row is also O(log(m * n)). It's the same speed with more code.
- The idea of searching over positions instead of a real list leads into Koko Eating Bananas, which searches over speeds.

Time: O(log(m * n))   Space: O(1)
"""

#my code
class Solution:
    def searchMatrix(self, matrix, target):
        rows = len(matrix)
        cols = len(matrix[0])

        # Treat the grid as one sorted list with rows * cols positions
        left = 0
        right = rows * cols - 1

        while left <= right:
            middle = (left + right) // 2

            # Convert the position back to a cell in the grid
            row = middle // cols  # How many full rows come before this position
            col = middle % cols  # How far along the current row it is
            value = matrix[row][col]

            if value == target:
                return True
            elif value < target:
                # Too small, so the target can only be after this position
                left = middle + 1
            else:
                # Too big, so the target can only be before this position
                right = middle - 1

        # Every position has been ruled out
        return False


if __name__ == "__main__":
    s = Solution()
    # Examples from the LeetCode problem
    assert s.searchMatrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3) is True
    assert s.searchMatrix([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13) is False
    # My own extra edge cases
    assert s.searchMatrix([[1]], 1) is True
    assert s.searchMatrix([[1], [3], [5]], 5) is True
    assert s.searchMatrix([[1, 3, 5]], 6) is False
    print("all good")
