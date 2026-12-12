"""
150. Evaluate Reverse Polish Notation  (Medium)  -  Stack
https://leetcode.com/problems/evaluate-reverse-polish-notation/

The problem: Given a list of tokens for an expression written in postfix form (operator after
its two operands), work out the integer result. Division truncates towards zero.

TLDR
- Numbers go onto a stack. An operator pops the top two, applies itself, and pushes the result back.
- Order matters for - and /. The first pop is the right operand, the second pop is the left one.
- When the tokens run out, the single value left on the stack is the answer.

Key learning points
- There is no brute force to speak of. Postfix was designed so a stack evaluates it in one pass with no brackets.
- Python's // floors towards negative infinity (-7 // 2 is -4), so I use int(a / b) to truncate towards zero like LeetCode wants.
- Popping in the wrong order gives 3 - 5 instead of 5 - 3. Checking with "4 13 5 / +" catches it quickly.
- The "push operands, pop on operator" idea comes back in Basic Calculator and Decode String.

Time: O(n)   Space: O(n) for the stack
"""

#my code
class Solution:
    def evalRPN(self, tokens):
        stack = []  # Holds the numbers waiting for an operator

        for token in tokens:
            if token == "+" or token == "-" or token == "*" or token == "/":
                # The right operand was pushed last, so it comes off first
                right = stack.pop()
                left = stack.pop()

                if token == "+":
                    result = left + right
                elif token == "-":
                    result = left - right
                elif token == "*":
                    result = left * right
                else:
                    # Truncate towards zero, not floor, so -7 / 2 gives -3
                    result = int(left / right)

                stack.append(result)
            else:
                # Anything that isn't an operator is a number, including negatives like "-11"
                stack.append(int(token))

        # A valid expression always leaves exactly one value
        return stack[-1]


if __name__ == "__main__":
    s = Solution()
    # Examples from the LeetCode problem
    assert s.evalRPN(["2", "1", "+", "3", "*"]) == 9
    assert s.evalRPN(["4", "13", "5", "/", "+"]) == 6
    assert s.evalRPN(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]) == 22
    # My own extra edge cases
    assert s.evalRPN(["42"]) == 42
    assert s.evalRPN(["-7", "2", "/"]) == -3
    assert s.evalRPN(["3", "5", "-"]) == -2
    print("all good")
