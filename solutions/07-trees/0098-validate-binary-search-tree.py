"""
98. Validate Binary Search Tree  (Medium)  -  Trees
https://leetcode.com/problems/validate-binary-search-tree/

The problem: Given the root of a binary tree, decide whether it is a valid binary search tree. Every
value in a node's left subtree must be strictly smaller than it, and every value in its right subtree
strictly bigger, all the way down.

TLDR
- Each node has a range it must fall inside, set by all its ancestors, not just its parent.
- Start the root with no limits. Going left tightens the upper bound, going right tightens the lower bound.
- If any node falls outside its range, the whole tree is invalid.

Key learning points
- The trap is only comparing a node with its direct children. In [5, 4, 6, None, None, 3, 7] the 3 is fine next to 6, but it sits in 5's right subtree, so it breaks the rule.
- Brute force checks every node against its whole subtree, which is O(n^2). Passing the bounds down makes it one pass.
- Duplicates are not allowed, so the checks are strict: equal to a bound means invalid.
- Another way is an in-order traversal, which must give strictly increasing values. Kth Smallest Element in a BST uses that same in-order idea.

Time: O(n)   Space: O(h) for the recursion stack, where h is the height of the tree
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
    def isValidBST(self, root):
        # The root can be anything, so start with no limits on either side
        return self.in_range(root, float("-inf"), float("inf"))

    def in_range(self, node, low, high):
        # An empty spot can't break the rules
        if node is None:
            return True

        # This node must sit strictly between every limit its ancestors set
        if node.val <= low or node.val >= high:
            return False

        # Everything on the left must stay below this node
        if not self.in_range(node.left, low, node.val):
            return False
        # Everything on the right must stay above this node
        return self.in_range(node.right, node.val, high)


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.isValidBST(build_tree([2, 1, 3])) is True
    assert sol.isValidBST(build_tree([5, 1, 4, None, None, 3, 6])) is False
    # My own extra edge cases
    # The 3 is fine next to its parent 6, but it is smaller than the root 5
    assert sol.isValidBST(build_tree([5, 4, 6, None, None, 3, 7])) is False
    # Duplicates are not allowed
    assert sol.isValidBST(build_tree([2, 2, 2])) is False
    # A single node is always valid, even at the edge of the int range
    assert sol.isValidBST(build_tree([-2147483648])) is True
    print("all good")
