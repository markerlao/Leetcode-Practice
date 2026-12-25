"""
226. Invert Binary Tree  (Easy)  -  Trees
https://leetcode.com/problems/invert-binary-tree/

The problem: Given the root of a binary tree, flip it into its mirror image, so every node's
left and right children swap places. Return the root.

TLDR
- Mirroring the whole tree just means swapping the two children at every single node.
- Swap the children at the current node, then do the same to each subtree with recursion.
- An empty node has nothing to swap, so None is the base case.

Key learning points
- There is no brute force to beat here. Every node has to be visited once, so O(n) is already the best.
- This is the basic recursive tree template: handle the base case, do the work at this node, recurse left and right.
- The same swap works with a queue (BFS) or a stack instead of recursion. The order of visiting does not matter.
- Edge cases: an empty tree returns None, and a single node comes back unchanged.
- Same Tree, Symmetric Tree and Subtree of Another Tree use the same "do something at each node and recurse" shape.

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


def to_list(root):
    # Turns a tree back into LeetCode's level-order list so I can compare results
    values = []
    nodes = [root]
    front = 0
    while front < len(nodes):
        node = nodes[front]
        front += 1
        if node is None:
            values.append(None)
        else:
            values.append(node.val)
            nodes.append(node.left)
            nodes.append(node.right)
    # LeetCode leaves off the trailing gaps
    while len(values) > 0 and values[-1] is None:
        values.pop()
    return values


#my code
class Solution:
    def invertTree(self, root):
        # An empty spot has no children to swap
        if root is None:
            return None

        # Swap the two children at this node
        old_left = root.left
        root.left = root.right
        root.right = old_left

        # Now mirror everything below each child
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert to_list(sol.invertTree(build_tree([4, 2, 7, 1, 3, 6, 9]))) == [4, 7, 2, 9, 6, 3, 1]
    assert to_list(sol.invertTree(build_tree([2, 1, 3]))) == [2, 3, 1]
    assert to_list(sol.invertTree(build_tree([]))) == []
    # My own extra edge cases
    assert to_list(sol.invertTree(build_tree([1]))) == [1]
    assert to_list(sol.invertTree(build_tree([1, 2, None, 3]))) == [1, None, 2, None, 3]
    print("all good")
