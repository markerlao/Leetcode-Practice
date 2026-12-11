"""
155. Min Stack  (Medium)  -  Stack
https://leetcode.com/problems/min-stack/

The problem: Design a stack that supports push, pop, top and getMin, where getMin returns the
smallest value currently in the stack. Every operation has to run in O(1) time.

TLDR
- Keep a second stack that stores the minimum at each level of the main stack.
- On push, the new minimum is the smaller of the value and the current minimum. Push that onto the min stack.
- On pop, pop both stacks together. The top of the min stack is always the answer to getMin.

Key learning points
- Brute force scans the whole stack on every getMin, which is O(n). A single "current min" variable breaks as soon as the min is popped.
- The trick is to remember the minimum as it was at each height, so popping automatically restores the old minimum.
- Pushing a duplicate of the current min still works, because each level stores its own copy.
- Storing extra state next to each element to answer a query in O(1) comes back in problems like Max Stack and Stock Span.

Time: O(1) for every operation   Space: O(n) for the two stacks
"""

#my code
class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []  # min_stack[i] is the smallest value in stack[0..i]

    def push(self, val):
        self.stack.append(val)
        # The new minimum is either this value or the minimum below it
        if len(self.min_stack) == 0 or val < self.min_stack[-1]:
            self.min_stack.append(val)
        else:
            self.min_stack.append(self.min_stack[-1])

    def pop(self):
        # Pop both so the min stack always matches the main stack's height
        self.stack.pop()
        self.min_stack.pop()

    def top(self):
        return self.stack[-1]

    def getMin(self):
        return self.min_stack[-1]


if __name__ == "__main__":
    # Examples from the LeetCode problem
    min_stack = MinStack()
    min_stack.push(-2)
    min_stack.push(0)
    min_stack.push(-3)
    assert min_stack.getMin() == -3
    min_stack.pop()
    assert min_stack.top() == 0
    assert min_stack.getMin() == -2
    # My own extra edge cases
    dupes = MinStack()
    dupes.push(1)
    dupes.push(1)
    dupes.pop()
    assert dupes.getMin() == 1
    rising = MinStack()
    rising.push(5)
    rising.push(7)
    rising.push(3)
    rising.pop()
    assert rising.getMin() == 5
    assert rising.top() == 7
    print("all good")
