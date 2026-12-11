"""
20. Valid Parentheses  (Easy)  -  Stack
https://leetcode.com/problems/valid-parentheses/

The problem: Given a string made only of the brackets ( ) [ ] { }, return True if every opening
bracket is closed by the same type of bracket, in the right order.

TLDR
- The most recent unclosed opener is the one the next closer must match. That is exactly a stack.
- Push every opener. On a closer, the top of the stack must be its matching opener, otherwise False.
- At the end the stack must be empty, or some opener was never closed.

Key learning points
- Brute force keeps deleting "()", "[]" and "{}" pairs until nothing changes, which is O(n^2).
- A dict from each closer to its opener keeps the matching check to one line and avoids a pile of if statements.
- Edge cases: a closer with an empty stack (e.g. ")"), and leftover openers (e.g. "((") both mean False.
- "Last opened, first closed" is the core stack pattern. Min Stack, Evaluate Reverse Polish Notation and Generate Parentheses build on it.

Time: O(n)   Space: O(n) for the stack
"""

#my code
class Solution:
    def isValid(self, s):
        # Each closing bracket mapped to the opening bracket it needs
        pairs = {")": "(", "]": "[", "}": "{"}
        stack = []  # Openers still waiting to be closed

        for c in s:
            if c in pairs:
                # A closer must match the most recent unclosed opener
                if len(stack) == 0 or stack[-1] != pairs[c]:
                    return False
                stack.pop()
            else:
                stack.append(c)

        # Anything left over was opened but never closed
        return len(stack) == 0


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.isValid("()") is True
    assert sol.isValid("()[]{}") is True
    assert sol.isValid("(]") is False
    assert sol.isValid("([])") is True
    # My own extra edge cases
    assert sol.isValid("([)]") is False
    assert sol.isValid("]") is False
    assert sol.isValid("((") is False
    print("all good")
