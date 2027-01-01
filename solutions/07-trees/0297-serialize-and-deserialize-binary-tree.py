"""
297. Serialize and Deserialize Binary Tree  (Hard)  -  Trees
https://leetcode.com/problems/serialize-and-deserialize-binary-tree/

The problem: Design two functions. One turns a binary tree into a string, the other turns that
string back into the exact same tree. The string format is up to me, as long as the round trip works.

TLDR
- Walk the tree in preorder (node, left, right) and write every value, including a marker "N" for each empty spot.
- The "N" markers are what make the string unambiguous. Without them I can't tell where a subtree ends.
- To rebuild, read the values back in the same preorder. Each value becomes a node, then I build its left and right from the values that follow.

Key learning points
- Preorder on its own can't rebuild a tree, which is why Construct Binary Tree needed inorder too. Recording the null spots fixes that with one traversal.
- The rebuild uses a shared index that only moves forward, so every value is read exactly once. Slicing the list on each call would make it O(n^2).
- Edge cases: an empty tree becomes "N", and negative or multi-digit values are fine because I split on commas, not characters.
- BFS with a queue works too and matches LeetCode's own [1,2,null,...] format. Deep chains can hit Python's recursion limit with DFS, so BFS is the safer choice for huge lopsided trees.

Time: O(n) for both   Space: O(n) for the string, plus O(h) recursion stack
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


def to_list(root):
    # Turns a tree back into LeetCode's level-order list so I can compare with the expected output
    result = []
    level = [root]
    front = 0
    while front < len(level):
        node = level[front]
        front += 1
        if node is None:
            result.append(None)
        else:
            result.append(node.val)
            level.append(node.left)
            level.append(node.right)
    # LeetCode drops the trailing gaps at the end
    while len(result) > 0 and result[-1] is None:
        result.pop()
    return result


#my code
class Codec:
    def serialize(self, root):
        parts = []
        self.write(root, parts)
        # Commas between values so "12" and "1","2" can't be confused
        return ",".join(parts)

    def write(self, node, parts):
        # Record the empty spot too, otherwise the shape of the tree is lost
        if node is None:
            parts.append("N")
            return
        # Preorder: the node first, then everything on its left, then everything on its right
        parts.append(str(node.val))
        self.write(node.left, parts)
        self.write(node.right, parts)

    def deserialize(self, data):
        self.values = data.split(",")
        self.index = 0  # Shared position in the list, only ever moves forward
        return self.read()

    def read(self):
        value = self.values[self.index]
        self.index += 1
        # An "N" means this spot was empty when I wrote it
        if value == "N":
            return None
        node = TreeNode(int(value))
        # Same order as writing: the left subtree's values come first, then the right's
        node.left = self.read()
        node.right = self.read()
        return node


if __name__ == "__main__":
    # LeetCode checks the round trip: deserialize(serialize(root)) must give back the same tree
    ser = Codec()
    deser = Codec()
    # Examples from the LeetCode problem
    assert to_list(deser.deserialize(ser.serialize(build_tree([1, 2, 3, None, None, 4, 5])))) == [1, 2, 3, None, None, 4, 5]
    assert to_list(deser.deserialize(ser.serialize(build_tree([])))) == []
    # My own extra edge cases
    # Negative and multi-digit values survive the trip
    assert to_list(deser.deserialize(ser.serialize(build_tree([-100, 25, None, 1000])))) == [-100, 25, None, 1000]
    # A lopsided chain going right
    assert to_list(deser.deserialize(ser.serialize(build_tree([1, None, 2, None, 3])))) == [1, None, 2, None, 3]
    assert ser.serialize(build_tree([1, 2])) == "1,2,N,N,N"
    print("all good")
