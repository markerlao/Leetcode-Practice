"""
138. Copy List with Random Pointer  (Medium)  -  Linked List
https://leetcode.com/problems/copy-list-with-random-pointer/

The problem: Each node in a linked list has a next pointer and an extra random pointer that can
point to any node in the list or to None. I need to build a deep copy, made of brand new nodes,
where every next and random pointer points into the new list, never the old one.

TLDR
- The hard part is the random pointer. It can point forward to a node I haven't copied yet.
- Pass 1: walk the list and make a copy of every node, storing old node -> new node in a dict.
- Pass 2: walk again and wire up each copy's next and random by looking them up in the dict.

Key learning points
- Doing it in one pass is awkward because random can jump ahead. Splitting "create nodes" and "connect nodes" into two passes removes that problem.
- The dict is keyed by the node object itself, not its value. Values can repeat (see example 3), nodes can't.
- Mapping None -> None in the dict means I never need a special case when next or random is None.
- There is an O(1) extra space version: insert each copy right after its original (A -> A' -> B -> B'), set copy.random = original.random.next, then split the two lists apart. Same idea as the dict, but the list itself stores the mapping.
- The "old node -> new node" map comes back in Clone Graph, where neighbours can also point to nodes not copied yet.

Time: O(n)   Space: O(n) for the dict
"""


class Node:
    def __init__(self, x, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random


def build_list(pairs):
    # Builds a list from LeetCode's [val, random_index] format and returns its head
    nodes = []
    for pair in pairs:
        nodes.append(Node(pair[0]))
    for i in range(len(nodes)):
        if i + 1 < len(nodes):
            nodes[i].next = nodes[i + 1]
        random_index = pairs[i][1]
        if random_index is not None:
            nodes[i].random = nodes[random_index]
    if len(nodes) == 0:
        return None
    return nodes[0]


def to_pairs(head):
    # Turns a list back into [val, random_index] pairs so I can compare results
    nodes = []
    current = head
    while current is not None:
        nodes.append(current)
        current = current.next
    pairs = []
    for node in nodes:
        random_index = None
        for i in range(len(nodes)):
            if nodes[i] is node.random:
                random_index = i
        pairs.append([node.val, random_index])
    return pairs


def shares_nodes(head_a, head_b):
    # True if any node object appears in both lists, i.e. the copy is not deep
    seen = set()
    while head_a is not None:
        seen.add(head_a)
        head_a = head_a.next
    while head_b is not None:
        if head_b in seen:
            return True
        head_b = head_b.next
    return False


#my code
class Solution:
    def copyRandomList(self, head):
        # Maps each old node to its copy. None maps to None so missing pointers need no special case
        old_to_new = {None: None}

        # Pass 1: create a copy of every node, without connecting anything yet
        current = head
        while current is not None:
            old_to_new[current] = Node(current.val)
            current = current.next

        # Pass 2: every copy exists now, so I can point next and random at the right copies
        current = head
        while current is not None:
            copy = old_to_new[current]
            copy.next = old_to_new[current.next]
            copy.random = old_to_new[current.random]
            current = current.next

        return old_to_new[head]


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    pairs = [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]
    head = build_list(pairs)
    copy = sol.copyRandomList(head)
    assert to_pairs(copy) == pairs
    assert shares_nodes(head, copy) is False
    pairs = [[1, 1], [2, 1]]
    head = build_list(pairs)
    copy = sol.copyRandomList(head)
    assert to_pairs(copy) == pairs
    assert shares_nodes(head, copy) is False
    pairs = [[3, None], [3, 0], [3, None]]
    head = build_list(pairs)
    copy = sol.copyRandomList(head)
    assert to_pairs(copy) == pairs
    assert shares_nodes(head, copy) is False
    # My own extra edge cases
    assert sol.copyRandomList(None) is None
    pairs = [[5, 0]]
    head = build_list(pairs)
    copy = sol.copyRandomList(head)
    assert to_pairs(copy) == pairs
    assert shares_nodes(head, copy) is False
    print("all good")
