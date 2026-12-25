"""
104. Maximum Depth of Binary Tree  (Easy)  -  Trees
https://leetcode.com/problems/maximum-depth-of-binary-tree/

The problem: Given the root of a binary tree, return how many nodes sit on the longest path
from the root down to a leaf.

TLDR
- The depth of a tree is 1 for the current node plus the deeper of its two subtrees.
- Recursion gives me the depth of each subtree for free, so I just take the bigger one and add 1.
- An empty tree has depth 0, which is the base case.

Key learning points
- Every node has to be looked at once, so O(n) is optimal. The only real choice is recursion or a loop.
- Recursive DFS is the shortest. BFS level by level with a queue also works: count the levels.
- Iterative DFS with a stack of (node, depth) pairs avoids Python's recursion limit on very deep trees.
- Edge cases: an empty tree is 0, and a tree that is one long chain has depth n.
- "Ask both children for an answer, then combine them" comes straight back in Diameter, Balanced Binary Tree and Max Path Sum.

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
    def maxDepth(self, root):
        # An empty tree adds no depth
        if root is None:
            return 0

        # Find out how deep each side goes
        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)

        # This node counts as 1, on top of the deeper side
        if left_depth > right_depth:
            return 1 + left_depth
        return 1 + right_depth


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.maxDepth(build_tree([3, 9, 20, None, None, 15, 7])) == 3
    assert sol.maxDepth(build_tree([1, None, 2])) == 2
    # My own extra edge cases
    assert sol.maxDepth(build_tree([])) == 0
    assert sol.maxDepth(build_tree([1, 2, None, 3, None, 4])) == 4
    print("all good")
