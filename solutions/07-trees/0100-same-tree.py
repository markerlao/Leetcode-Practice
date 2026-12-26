"""
100. Same Tree  (Easy)  -  Trees
https://leetcode.com/problems/same-tree/

The problem: Given the roots of two binary trees, decide whether they are identical. Both the
shape and every node's value have to match.

TLDR
- Two trees are the same if their roots match, their left subtrees are the same, and their right subtrees are the same.
- Base cases do most of the work: both empty means same, only one empty means different.
- Then compare the values and recurse on both sides together.

Key learning points
- There is no real brute force to beat here. Every node has to be checked once, so O(n) is already optimal.
- The order of the base cases matters. Check "both None" before "one None", otherwise I end up reading .val off None.
- Comparing in-order traversals alone is not enough, because different shapes can give the same list. Walking both trees in step checks shape too.
- Subtree of Another Tree calls this exact function at every node, and Symmetric Tree is the same idea with left and right swapped.

Time: O(n)   Space: O(h) for the recursion stack, h = height of the smaller tree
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
    def isSameTree(self, p, q):
        # Both ran out at the same spot, so the shapes still agree
        if p is None and q is None:
            return True

        # Only one ran out, so the shapes differ
        if p is None or q is None:
            return False

        # Both exist, so the values have to match
        if p.val != q.val:
            return False

        # This node matches. Now both subtrees have to match as well.
        if not self.isSameTree(p.left, q.left):
            return False
        return self.isSameTree(p.right, q.right)


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.isSameTree(build_tree([1, 2, 3]), build_tree([1, 2, 3])) == True
    assert sol.isSameTree(build_tree([1, 2]), build_tree([1, None, 2])) == False
    assert sol.isSameTree(build_tree([1, 2, 1]), build_tree([1, 1, 2])) == False
    # My own extra edge cases
    assert sol.isSameTree(build_tree([]), build_tree([])) == True
    assert sol.isSameTree(build_tree([1]), build_tree([])) == False
    print("all good")
