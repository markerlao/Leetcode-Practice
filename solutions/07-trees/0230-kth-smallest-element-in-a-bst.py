"""
230. Kth Smallest Element in a BST  (Medium)  -  Trees
https://leetcode.com/problems/kth-smallest-element-in-a-bst/

The problem: Given the root of a binary search tree and a number k, return the kth smallest value in
the tree, counting from 1.

TLDR
- An in-order traversal (left, node, right) of a BST visits the values in sorted order.
- So I walk in-order and count. The kth node I visit is the answer.
- Doing it with my own stack lets me stop the moment I hit k, instead of visiting the whole tree.

Key learning points
- Brute force collects every value into a list and sorts it, which is O(n log n). In-order skips the sort because the BST is already ordered.
- The iterative pattern: go left as far as possible pushing nodes, pop one, visit it, then move to its right child.
- Stopping early makes it O(h + k) instead of O(n). The recursive version works too, but it is awkward to stop early.
- In-order giving sorted output is the same fact Validate Binary Search Tree can use. The follow-up (many inserts and queries) is solved by storing subtree sizes in each node.

Time: O(h + k)   Space: O(h) for the stack, where h is the height of the tree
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
    def kthSmallest(self, root, k):
        stack = []  # Nodes I have passed on the way left but not visited yet
        node = root
        visited = 0

        while node is not None or len(stack) > 0:
            # Go as far left as possible, since smaller values live there
            while node is not None:
                stack.append(node)
                node = node.left

            # The top of the stack is the smallest value I haven't visited yet
            node = stack.pop()
            visited += 1
            if visited == k:
                return node.val

            # Everything in the right subtree comes next in sorted order
            node = node.right

        return -1  # Problem guarantees k is valid, so this never happens


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.kthSmallest(build_tree([3, 1, 4, None, 2]), 1) == 1
    assert sol.kthSmallest(build_tree([5, 3, 6, 2, 4, None, None, 1]), 3) == 3
    # My own extra edge cases
    # A single node with k = 1
    assert sol.kthSmallest(build_tree([7]), 1) == 7
    # k equal to the number of nodes gives the largest value
    assert sol.kthSmallest(build_tree([5, 3, 6, 2, 4, None, None, 1]), 6) == 6
    print("all good")
