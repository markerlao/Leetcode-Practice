"""
105. Construct Binary Tree from Preorder and Inorder Traversal  (Medium)  -  Trees
https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/

The problem: I get two lists of the same tree's values, one in preorder and one in inorder, with
no duplicate values. I have to rebuild the tree and return its root.

TLDR
- The first value in preorder is always the root of the current subtree.
- Finding that root in inorder splits it: everything to its left is the left subtree, everything to its right is the right subtree.
- Walk preorder with one pointer, build the left subtree before the right, and use a hashmap so each inorder lookup is O(1).

Key learning points
- Brute force searches inorder for the root on every call and slices new lists each time, which is O(n^2).
- Storing value -> inorder index in a dict and passing index bounds instead of slices brings it down to O(n).
- The order matters. Preorder is root, left, right, so I must build the whole left subtree before the right one, or the pointer reads the wrong values.
- An empty range (left > right) means no node there. The same split-by-root idea solves 106 (inorder and postorder) and Serialize and Deserialize Binary Tree.

Time: O(n)   Space: O(n) for the dict, plus O(h) for the recursion, where h is the height of the tree
"""


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def tree_to_list(root):
    # Turns a tree into LeetCode's level-order list (None for a gap) so I can compare answers
    result = []
    queue = [root]
    front = 0
    while front < len(queue):
        node = queue[front]
        front += 1
        if node is None:
            result.append(None)
        else:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
    # LeetCode drops the trailing gaps at the end
    while len(result) > 0 and result[-1] is None:
        result.pop()
    return result


#my code
class Solution:
    def buildTree(self, preorder, inorder):
        # Where each value sits in inorder, so finding the root is O(1)
        inorder_index = {}
        for i in range(len(inorder)):
            inorder_index[inorder[i]] = i

        # The next preorder value to use as a root
        self.pre_index = 0

        def build(left, right):
            # No values in this range, so there is no node here
            if left > right:
                return None

            # Preorder gives the roots in order, so the next one is this subtree's root
            root_val = preorder[self.pre_index]
            self.pre_index += 1
            root = TreeNode(root_val)

            # Everything before the root in inorder is on its left, everything after is on its right
            mid = inorder_index[root_val]
            # Left first, because preorder lists the whole left subtree before the right one
            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)
            return root

        return build(0, len(inorder) - 1)


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert tree_to_list(sol.buildTree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])) == [3, 9, 20, None, None, 15, 7]
    assert tree_to_list(sol.buildTree([-1], [-1])) == [-1]
    # My own extra edge cases
    # Every node only has a left child, so preorder is the reverse of inorder
    assert tree_to_list(sol.buildTree([3, 2, 1], [1, 2, 3])) == [3, 2, None, 1]
    # A full tree with seven nodes
    assert tree_to_list(sol.buildTree([4, 2, 1, 3, 6, 5, 7], [1, 2, 3, 4, 5, 6, 7])) == [4, 2, 6, 1, 3, 5, 7]
    print("all good")
