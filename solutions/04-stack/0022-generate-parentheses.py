"""
22. Generate Parentheses  (Medium)  -  Stack
https://leetcode.com/problems/generate-parentheses/

The problem: Given n pairs of brackets, list every string of length 2n where the brackets are
correctly matched.

TLDR
- Build the string one bracket at a time with backtracking, keeping count of opens and closes used.
- I can add "(" while I have used fewer than n of them.
- I can add ")" only while closes are fewer than opens. That rule alone keeps every string valid.

Key learning points
- Brute force builds all 2^(2n) strings and checks each one with the Valid Parentheses stack, which wastes most of the work.
- The trick is to never build an invalid prefix, so every finished string is already an answer.
- The current string acts like a stack. Appending is a push, and removing the last character after the recursive call is the pop that undoes my choice.
- This choose, explore, undo shape is the template for Subsets, Permutations and Combination Sum later on.

Time: O(4^n / sqrt(n)), the number of valid strings (Catalan number) times their length
Space: O(n) for the recursion and current string, not counting the output
"""

#my code
class Solution:
    def generateParenthesis(self, n):
        result = []
        current = []  # The brackets chosen so far, used like a stack

        def backtrack(open_count, close_count):
            # Used all n pairs, so the string is complete and valid
            if open_count == n and close_count == n:
                result.append("".join(current))
                return

            # Can open a new bracket as long as some are left
            if open_count < n:
                current.append("(")
                backtrack(open_count + 1, close_count)
                current.pop()  # Undo the choice before trying the next one

            # Can only close a bracket that has already been opened
            if close_count < open_count:
                current.append(")")
                backtrack(open_count, close_count + 1)
                current.pop()

        backtrack(0, 0)
        return result


if __name__ == "__main__":
    s = Solution()
    # Examples from the LeetCode problem
    assert s.generateParenthesis(3) == ["((()))", "(()())", "(())()", "()(())", "()()()"]
    assert s.generateParenthesis(1) == ["()"]
    # My own extra edge cases
    assert s.generateParenthesis(2) == ["(())", "()()"]
    assert len(s.generateParenthesis(4)) == 14
    print("all good")
