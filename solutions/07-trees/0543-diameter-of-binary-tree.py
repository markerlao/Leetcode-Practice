"""
543. Diameter of Binary Tree  (Easy)  -  Trees
https://leetcode.com/problems/diameter-of-binary-tree/

The problem: Given the root of a binary tree, return the number of edges on the longest path
between any two nodes. The path does not have to go through the root.

TLDR
- The longest path that bends at a node is the height of its left side plus the height of its right side.
- One DFS returns each node's height, and on the way it checks left height + right height against the best so far.
- The answer can bend at any node, not just the root, so I keep a running best instead of returning it directly.

Key learning points
- Brute force calls a separate height function at every node, which is O(n^2) on a long chain.
- The trick is that one recursive function returns one thing (height) but updates another (the best diameter) as a side effect.
- Height here counts nodes, so left + right gives edges directly. Mixing up nodes and edges is the easy mistake.
- Edge cases: a single node has diameter 0, and the best path can sit entirely inside one subtree.
- Balanced Binary Tree and Binary Tree Maximum Path Sum use the same "return height, track the answer separately" pattern.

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
    def diameterOfBinaryTree(self, root):
        # Longest path found so far, in edges. Stored on self so the helper can update it.
        self.best = 0
        self.height(root)
        return self.best

    def height(self, node):
        # An empty spot has no nodes below it
        if node is None:
            return 0

        left_height = self.height(node.left)
        right_height = self.height(node.right)

        # The longest path bending at this node goes down both sides
        if left_height + right_height > self.best:
            self.best = left_height + right_height

        # My parent only gets to use one side, so pass up the taller one plus this node
        if left_height > right_height:
            return 1 + left_height
        return 1 + right_height


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.diameterOfBinaryTree(build_tree([1, 2, 3, 4, 5])) == 3
    assert sol.diameterOfBinaryTree(build_tree([1, 2])) == 1
    # My own extra edge cases
    assert sol.diameterOfBinaryTree(build_tree([1])) == 0
    # Best path sits inside the left subtree and never touches the root
    assert sol.diameterOfBinaryTree(build_tree([1, 2, None, 3, 4, 5, None, None, 6, 7, None, None, 8])) == 6
    print("all good")
