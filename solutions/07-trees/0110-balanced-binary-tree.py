"""
110. Balanced Binary Tree  (Easy)  -  Trees
https://leetcode.com/problems/balanced-binary-tree/

The problem: Given the root of a binary tree, decide whether it is height-balanced. That means at
every node, the heights of the left and right subtrees differ by at most one.

TLDR
- Every node needs its left height and right height, so one bottom-up DFS that returns height does the job.
- If any subtree is unbalanced, I return -1 instead of a height. That signal travels straight up to the root.
- At each node, if either side is -1 or the heights differ by more than 1, return -1. Otherwise return the normal height.

Key learning points
- Brute force calls a separate height function at every node and checks the difference, which is O(n^2) on a long chain.
- The trick is packing two answers into one return value: a real height means balanced, -1 means broken. No second pass needed.
- It is the same "return height, check something on the way" pattern as Diameter of Binary Tree.
- Edge cases: an empty tree counts as balanced, and the root can look fine while a node deep down is not.

Time: O(n)   Space: O(h) for the recursion stack, h = height of the tree
"""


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
    def isBalanced(self, root):
        # -1 means some subtree somewhere is unbalanced
        return self.height(root) != -1

    def height(self, node):
        # An empty spot is balanced with height 0
        if node is None:
            return 0

        left_height = self.height(node.left)
        if left_height == -1:
            return -1  # Already broken below, no point looking at the right side

        right_height = self.height(node.right)
        if right_height == -1:
            return -1

        # This node itself breaks the rule
        if abs(left_height - right_height) > 1:
            return -1

        # Balanced here, so pass up the real height
        if left_height > right_height:
            return 1 + left_height
        return 1 + right_height


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.isBalanced(build_tree([3, 9, 20, None, None, 15, 7])) == True
    assert sol.isBalanced(build_tree([1, 2, 2, 3, 3, None, None, 4, 4])) == False
    assert sol.isBalanced(build_tree([])) == True
    # My own extra edge cases
    assert sol.isBalanced(build_tree([1])) == True
    # Both children of the root have height 2, but each one is a chain, so they are unbalanced
    assert sol.isBalanced(build_tree([1, 2, 3, 4, None, None, 5, 6, None, None, 7])) == False
    print("all good")
