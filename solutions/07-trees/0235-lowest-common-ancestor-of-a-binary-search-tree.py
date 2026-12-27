"""
235. Lowest Common Ancestor of a Binary Search Tree  (Medium)  -  Trees
https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/

The problem: Given a binary search tree and two nodes p and q in it, return their lowest common
ancestor. That is the deepest node that has both p and q below it, and a node counts as below itself.

TLDR
- In a BST, smaller values live on the left and bigger values live on the right.
- Start at the root. If p and q are both smaller, the answer is on the left. If both are bigger, it is on the right.
- The first node where they split up (or where I land on p or q itself) is the answer.

Key learning points
- The general approach for any binary tree is to search both subtrees recursively, which is O(n). The BST ordering lets me pick one direction at each step instead.
- The split point is the trick. Once p and q go different ways, no deeper node can be an ancestor of both.
- Edge case: if the current node equals p or q, it is the answer, since a node is its own ancestor. The "not both smaller, not both bigger" check already covers this.
- Walking down a BST using comparisons comes back in Validate BST, Kth Smallest in a BST and Lowest Common Ancestor of a Binary Tree (236).

Time: O(h) where h is the height of the tree   Space: O(1) since I loop instead of recursing
"""


class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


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


def find_node(root, value):
    # Walks down the BST to the node holding value, so the tests can pass real nodes as p and q
    node = root
    while node is not None and node.val != value:
        if value < node.val:
            node = node.left
        else:
            node = node.right
    return node


#my code
class Solution:
    def lowestCommonAncestor(self, root, p, q):
        node = root

        while node is not None:
            # Both are smaller, so both live in the left subtree
            if p.val < node.val and q.val < node.val:
                node = node.left
            # Both are bigger, so both live in the right subtree
            elif p.val > node.val and q.val > node.val:
                node = node.right
            # They split here, or one of them is this node, so this is the lowest shared ancestor
            else:
                return node

        return None  # Problem says p and q are always in the tree, so this never happens


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    root = build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
    assert sol.lowestCommonAncestor(root, find_node(root, 2), find_node(root, 8)).val == 6
    assert sol.lowestCommonAncestor(root, find_node(root, 2), find_node(root, 4)).val == 2
    root = build_tree([2, 1])
    assert sol.lowestCommonAncestor(root, find_node(root, 2), find_node(root, 1)).val == 2
    # My own extra edge cases
    # Both nodes deep in the same subtree, so the answer is not the root
    root = build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
    assert sol.lowestCommonAncestor(root, find_node(root, 3), find_node(root, 5)).val == 4
    # p and q are the same node
    assert sol.lowestCommonAncestor(root, find_node(root, 7), find_node(root, 7)).val == 7
    print("all good")
