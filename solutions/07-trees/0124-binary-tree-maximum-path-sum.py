"""
124. Binary Tree Maximum Path Sum  (Hard)  -  Trees
https://leetcode.com/problems/binary-tree-maximum-path-sum/

The problem: Given the root of a binary tree, return the largest sum I can get from any path.
A path is any chain of connected nodes with no node used twice, it needs at least one node,
and it does not have to pass through the root.

TLDR
- Every path has one highest node where it bends. At that node the sum is node + best left branch + best right branch.
- One DFS returns the best single branch going down from each node, and on the way checks the bent path against the best so far.
- A branch with a negative sum only makes things worse, so I treat it as 0 and leave it out.

Key learning points
- Brute force tries every node as the bend point and recomputes branch sums each time, which is O(n^2) on a long chain.
- It is the same pattern as Diameter of Binary Tree: return one thing (best branch) and update another (best path) as a side effect.
- My parent can only use one side of me, so I return node + the bigger branch, never node + both branches.
- Edge case: all values negative. The answer is then the least negative single node, so the best must start at the root's value, not 0.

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
    def maxPathSum(self, root):
        # Start with a real node value, not 0, so an all-negative tree still gives the right answer
        self.best = root.val
        self.best_branch(root)
        return self.best

    def best_branch(self, node):
        # An empty spot adds nothing to a path
        if node is None:
            return 0

        left = self.best_branch(node.left)
        right = self.best_branch(node.right)

        # A negative branch only drags the sum down, so I drop it
        if left < 0:
            left = 0
        if right < 0:
            right = 0

        # The best path that bends at this node uses both sides
        path_here = node.val + left + right
        if path_here > self.best:
            self.best = path_here

        # My parent can only continue down one side, so pass up the bigger one
        if left > right:
            return node.val + left
        return node.val + right


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.maxPathSum(build_tree([1, 2, 3])) == 6
    assert sol.maxPathSum(build_tree([-10, 9, 20, None, None, 15, 7])) == 42
    # My own extra edge cases
    assert sol.maxPathSum(build_tree([-3])) == -3
    # All negative: the best path is just the least negative node
    assert sol.maxPathSum(build_tree([-2, -1, -5])) == -1
    # Best path sits in the right subtree and skips the root
    assert sol.maxPathSum(build_tree([-50, 1, 10, None, None, 4, 6])) == 20
    print("all good")
