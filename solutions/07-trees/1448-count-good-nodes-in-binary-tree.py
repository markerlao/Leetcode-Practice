"""
1448. Count Good Nodes in Binary Tree  (Medium)  -  Trees
https://leetcode.com/problems/count-good-nodes-in-binary-tree/

The problem: A node is "good" if nothing on the path from the root down to it has a bigger value.
Count how many good nodes the tree has. The root always counts.

TLDR
- Walk the tree with DFS and carry the biggest value seen so far on the current path.
- A node is good if its value is at least that maximum.
- Pass the updated maximum down to both children and add up the counts.

Key learning points
- Brute force would re-walk the path from the root for every node, which is O(n * h). Carrying the maximum down makes it one pass.
- The trick is passing information down the recursion (top-down), not just returning answers up like Maximum Depth does.
- Equal values count as good, so the check is >=, not >.
- The same "carry a value down the path" idea comes back in Validate Binary Search Tree, where I pass down lower and upper bounds.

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
    def goodNodes(self, root):
        # The root has nothing above it, so start the path maximum at its own value
        return self.count_good(root, root.val)

    def count_good(self, node, path_max):
        # An empty spot adds nothing
        if node is None:
            return 0

        count = 0
        # Nothing above this node is bigger, so it is good
        if node.val >= path_max:
            count = 1
            path_max = node.val  # This node is the new biggest on the path

        # Both children share the same path above them
        count += self.count_good(node.left, path_max)
        count += self.count_good(node.right, path_max)
        return count


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.goodNodes(build_tree([3, 1, 4, 3, None, 1, 5])) == 4
    assert sol.goodNodes(build_tree([3, 3, None, 4, 2])) == 3
    assert sol.goodNodes(build_tree([1])) == 1
    # My own extra edge cases
    # Strictly decreasing path, so only the root is good
    assert sol.goodNodes(build_tree([5, 4, None, 3, None, 2])) == 1
    # All equal values are all good
    assert sol.goodNodes(build_tree([2, 2, 2, 2, 2])) == 5
    # Negative values work the same way
    assert sol.goodNodes(build_tree([-1, -5, 0])) == 2
    print("all good")
