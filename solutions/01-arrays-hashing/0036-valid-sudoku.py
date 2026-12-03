"""
36. Valid Sudoku  (Medium)  -  Arrays & Hashing
https://leetcode.com/problems/valid-sudoku/

The problem: Given a partly filled 9x9 Sudoku board, decide whether the digits placed so far break
any rule. No row, column or 3x3 box may contain the same digit twice. I don't have to solve it.

TLDR
- Keep one set per row, one per column and one per 3x3 box to remember which digits I've seen.
- Walk every cell once. If the digit is already in its row, column or box set, the board is invalid.
- The box for cell (r, c) is (r // 3) * 3 + c // 3, which numbers the nine boxes 0 to 8.

Key learning points
- Brute force checks each row, then each column, then each box in separate passes. Still fine here, but more code and more chances to slip.
- The box index formula is the real trick. Integer division by 3 squashes 0-8 down to 0-2 for both the row and the column.
- Empty cells are "." and must be skipped. Only filled digits count, and a valid board does not need to be solvable.
- The board is always 9x9, so time and space are technically O(1). Using sets for "have I seen this?" comes back in N-Queens and Sudoku Solver.

Time: O(81) = O(1)   Space: O(81) = O(1)
"""

#my code
class Solution:
    def isValidSudoku(self, board):
        # One set of seen digits for each row, each column and each 3x3 box
        rows = []
        cols = []
        boxes = []
        for i in range(9):
            rows.append(set())
            cols.append(set())
            boxes.append(set())

        for r in range(9):
            for c in range(9):
                digit = board[r][c]
                # Empty cells can't break any rule
                if digit == ".":
                    continue

                # Number the boxes 0 to 8, left to right, top to bottom
                box = (r // 3) * 3 + c // 3

                # Seen this digit already in the same row, column or box
                if digit in rows[r] or digit in cols[c] or digit in boxes[box]:
                    return False

                rows[r].add(digit)
                cols[c].add(digit)
                boxes[box].add(digit)

        return True


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    board1 = [["5", "3", ".", ".", "7", ".", ".", ".", "."],
              ["6", ".", ".", "1", "9", "5", ".", ".", "."],
              [".", "9", "8", ".", ".", ".", ".", "6", "."],
              ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
              ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
              ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
              [".", "6", ".", ".", ".", ".", "2", "8", "."],
              [".", ".", ".", "4", "1", "9", ".", ".", "5"],
              [".", ".", ".", ".", "8", ".", ".", "7", "9"]]
    assert sol.isValidSudoku(board1) is True
    board2 = [["8", "3", ".", ".", "7", ".", ".", ".", "."],
              ["6", ".", ".", "1", "9", "5", ".", ".", "."],
              [".", "9", "8", ".", ".", ".", ".", "6", "."],
              ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
              ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
              ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
              [".", "6", ".", ".", ".", ".", "2", "8", "."],
              [".", ".", ".", "4", "1", "9", ".", ".", "5"],
              [".", ".", ".", ".", "8", ".", ".", "7", "9"]]
    assert sol.isValidSudoku(board2) is False
    # My own extra edge cases
    empty = []
    for i in range(9):
        empty.append([".", ".", ".", ".", ".", ".", ".", ".", "."])
    assert sol.isValidSudoku(empty) is True
    # Same digit twice in the top-left box, but in different rows and columns
    empty[0][0] = "5"
    empty[2][2] = "5"
    assert sol.isValidSudoku(empty) is False
    print("all good")
