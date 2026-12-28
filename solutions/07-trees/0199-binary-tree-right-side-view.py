"""
199. Binary Tree Right Side View  (Medium)  -  Trees
https://leetcode.com/problems/binary-tree-right-side-view/

The problem: Imagine standing to the right of a binary tree and looking at it.
Return the values I can see from top to bottom, which is one node per level.

TLDR
- The node I can see on each level is simply the last node on that level, reading left to right.
- So this is Level Order Traversal with one change: only keep the last value of each level.
- Run BFS, process one full level per round, and record the node at the final position of the round.

Key learning points
- The visible node is not always a right child. If the right side is short, a left subtree can poke out further down (e.g. [1, 2, 3, 4] shows 4).
- Same level-splitting trick as Level Order Traversal: take the queue length first, then pop exactly that many.
- DFS also works: visit right before left, and record a node the first time I reach a new depth.
- Edge case: an empty tree returns [].

Time: O(n)   Space: O(n) for the queue, which can hold a whole level at once
"""

from collections import deque  # Double-ended queue: O(1) pops from the front, which BFS needs


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_tree(values):
    # Turns LeetCode's level-order list (None for a gap) into a tree and returns the root
    if len(values) == 0 or values[0] is None:
        return None
    root = TreeNode(values[0])
    waiting = [root]  # Nodes still waiting for their children, in level order
    front = 0
    i = 1
    while i < len(values):
        parent = waiting[front]
        front += 1
        if values[i] is not None:
            parent.left = TreeNode(values[i])
            waiting.append(parent.left)
        i += 1
        if i < len(values) and values[i] is not None:
            parent.right = TreeNode(values[i])
            waiting.append(parent.right)
        i += 1
    return root


#my code
class Solution:
    def rightSideView(self, root):
        result = []
        # Nothing to see in an empty tree
        if root is None:
            return result

        queue = deque()
        queue.append(root)

        while len(queue) > 0:
            # Everything in the queue right now is one full level
            level_size = len(queue)

            for i in range(level_size):
                node = queue.popleft()
                # The last node popped in this round is the rightmost one on the level
                if i == level_size - 1:
                    result.append(node.val)
                # Left before right, so the rightmost node always comes out last
                if node.left is not None:
                    queue.append(node.left)
                if node.right is not None:
                    queue.append(node.right)

        return result


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.rightSideView(build_tree([1, 2, 3, None, 5, None, 4])) == [1, 3, 4]
    assert sol.rightSideView(build_tree([1, 2, 3, 4, None, None, None, 5])) == [1, 3, 4, 5]
    assert sol.rightSideView(build_tree([1, None, 3])) == [1, 3]
    assert sol.rightSideView(build_tree([])) == []
    # My own extra edge cases
    # A tree that only leans left is still fully visible from the right
    assert sol.rightSideView(build_tree([1, 2, None, 3])) == [1, 2, 3]
    # The left subtree sticks out below the right one
    assert sol.rightSideView(build_tree([1, 2, 3, 4])) == [1, 3, 4]
    print("all good")
