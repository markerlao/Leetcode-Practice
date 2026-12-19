"""
141. Linked List Cycle  (Easy)  -  Linked List
https://leetcode.com/problems/linked-list-cycle/

The problem: Given the head of a linked list, return True if following the next pointers
ever loops back to a node I have already visited, and False if the list ends.

TLDR
- Send two pointers down the list: slow moves one step at a time, fast moves two.
- If there is no cycle, fast hits the end (None) and I return False.
- If there is a cycle, fast laps slow inside the loop and they land on the same node.

Key learning points
- Brute force stores every visited node in a set and checks for repeats. It is O(n) time but also O(n) space.
- Floyd's tortoise and hare gets O(1) space. Inside a cycle the gap between fast and slow shrinks by one each step, so they must meet.
- Compare nodes with "is", not values. Two different nodes can hold the same value.
- Edge cases: an empty list or a single node with no cycle. Checking fast and fast.next before moving handles both.
- Fast and slow pointers come back in Find the Duplicate Number, Reorder List (finding the middle) and Linked List Cycle II.

Time: O(n)   Space: O(1)
"""


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


def build_cycle_list(values, pos):
    # Builds a linked list and links the tail back to the node at index pos (-1 means no cycle)
    if len(values) == 0:
        return None
    nodes = []
    for value in values:
        nodes.append(ListNode(value))
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if pos != -1:
        nodes[len(nodes) - 1].next = nodes[pos]
    return nodes[0]


#my code
class Solution:
    def hasCycle(self, head):
        slow = head
        fast = head

        # Fast needs two nodes ahead of it to jump, otherwise the list ends
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            # Same node object means fast has lapped slow inside a loop
            if slow is fast:
                return True

        # Fast reached the end, so there is no loop
        return False


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert sol.hasCycle(build_cycle_list([3, 2, 0, -4], 1)) is True
    assert sol.hasCycle(build_cycle_list([1, 2], 0)) is True
    assert sol.hasCycle(build_cycle_list([1], -1)) is False
    # My own extra edge cases
    assert sol.hasCycle(build_cycle_list([], -1)) is False
    assert sol.hasCycle(build_cycle_list([1], 0)) is True
    assert sol.hasCycle(build_cycle_list([1, 1, 1, 1], -1)) is False
    print("all good")
