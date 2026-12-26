"""
572. Subtree of Another Tree  (Easy)  -  Trees
https://leetcode.com/problems/subtree-of-another-tree/

The problem: Given two binary trees, root and subRoot, decide whether subRoot appears inside root.
That means some node in root, together with everything below it, is identical to subRoot.

TLDR
- Walk every node of root. At each one, ask "Is the tree starting here the same as subRoot?"
- That question is exactly Same Tree, so I reuse that function.
- If the current node is not a match, try its left subtree, then its right subtree.

Key learning points
- This is the straightforward O(m * n) approach, and it is the one interviewers expect for an Easy.
- It is faster in practice than it sounds, because Same Tree usually stops at the first mismatched value.
- A subtree has to include all descendants. Matching the top part of subRoot is not enough, which is why Same Tree checks the None cases.
- Serialising both trees with markers for empty children and doing a string search gets O(m + n), but the markers have to be added carefully so 2 does not match inside 12.

Time: O(m * n) where m and n are the node counts   Space: O(h) for the recursion stack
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
    def isSubtree(self, root, subRoot):
        # Ran out of nodes in the big tree without finding a match
        if root is None:
            return False

        # The tree starting at this node is an exact copy of subRoot
        if self.isSameTree(root, subRoot):
            return True

        # Not here, so the match has to be somewhere further down
        if self.isSubtree(root.left, subRoot):
            return True
        return self.isSubtree(root.right, subRoot)

    def isSameTree(self, p, q):
        # Same as problem 100: shapes and values must match everywhere
        if p is None and q is None:
            return True
        if p is None or q is None:
            return False
        if p.val != q.val:
            return False
        if not self.isSameTree(p.left, q.left):
            return False
        return self.isSameTree(p.right, q.right)


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.isSubtree(build_tree([3, 4, 5, 1, 2]), build_tree([4, 1, 2])) == True
    assert sol.isSubtree(build_tree([3, 4, 5, 1, 2, None, None, None, None, 0]), build_tree([4, 1, 2])) == False
    # My own extra edge cases
    # The whole tree counts as a subtree of itself
    assert sol.isSubtree(build_tree([1, 2, 3]), build_tree([1, 2, 3])) == True
    # The values exist in the tree but not with the right shape
    assert sol.isSubtree(build_tree([1, 1]), build_tree([1, None, 1])) == False
    print("all good")
