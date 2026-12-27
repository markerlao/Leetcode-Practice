"""
102. Binary Tree Level Order Traversal  (Medium)  -  Trees
https://leetcode.com/problems/binary-tree-level-order-traversal/

The problem: Given a binary tree, return its values level by level, left to right.
Each level goes into its own list, so the result is a list of lists.

TLDR
- This is breadth-first search (BFS). I visit nodes in the order of their distance from the root.
- Keep a queue of nodes. At the start of each round, the queue holds exactly one full level.
- Record how many nodes are in the queue, pop that many, and push their children for the next level.

Key learning points
- Taking the queue length before the inner loop is the trick that splits the levels apart. Children added during the loop wait for the next round.
- A plain list with pop(0) works but each pop is O(n). collections.deque pops from the front in O(1), which keeps the whole thing O(n).
- DFS also works if I pass the depth down and append to result[depth], but BFS matches the question more naturally.
- Edge case: an empty tree returns [], not [[]].
- The same level-by-level BFS template comes back in Binary Tree Right Side View, Rotting Oranges and Walls and Gates.

Time: O(n)   Space: O(n) for the queue, which can hold a whole level at once
"""

from collections import deque  # Double-ended queue: O(1) pops from the front, which BFS needs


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
    def levelOrder(self, root):
        result = []
        # Empty tree has no levels at all
        if root is None:
            return result

        queue = deque()
        queue.append(root)

        while len(queue) > 0:
            # Everything in the queue right now is one full level
            level_size = len(queue)
            level = []

            for i in range(level_size):
                node = queue.popleft()
                level.append(node.val)
                # Children go to the back, so they get processed in the next round
                if node.left is not None:
                    queue.append(node.left)
                if node.right is not None:
                    queue.append(node.right)

            result.append(level)

        return result


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.levelOrder(build_tree([3, 9, 20, None, None, 15, 7])) == [[3], [9, 20], [15, 7]]
    assert sol.levelOrder(build_tree([1])) == [[1]]
    assert sol.levelOrder(build_tree([])) == []
    # My own extra edge cases
    # A tree that only leans right still gives one value per level
    assert sol.levelOrder(build_tree([1, None, 2, None, 3])) == [[1], [2], [3]]
    # Gaps in the middle of a level are skipped, not filled
    assert sol.levelOrder(build_tree([1, 2, 3, 4, None, None, 5])) == [[1], [2, 3], [4, 5]]
    print("all good")
