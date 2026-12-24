"""
25. Reverse Nodes in k-Group  (Hard)  -  Linked List
https://leetcode.com/problems/reverse-nodes-in-k-group/

The problem: I get the head of a linked list and a number k. I have to reverse the nodes k at a time
and return the new head. If the last group has fewer than k nodes, it stays in its original order.

TLDR
- Walk the list one group at a time. Before touching a group, check that it really has k nodes.
- Reverse the k nodes in place with the usual prev/curr pointer flip from Reverse Linked List.
- Stitch the reversed group back in: the node before the group points to its new front, and the old front (now the back) points to the next group.

Key learning points
- Brute force copies the values into a Python list, reverses each chunk and writes them back. That is O(n) extra space and dodges the real pointer work.
- A recursive version (reverse the first k, recurse on the rest) is shorter but uses O(n/k) stack space. The iterative version is O(1) extra space.
- A dummy node in front of the head means the first group needs no special case, same trick as Merge Two Sorted Lists.
- Edge cases: k = 1 changes nothing, k equal to the length reverses the whole list, and a short last group must be left alone.
- It builds directly on Reverse Linked List, and the "remember the node before and after a section" idea comes back in Reverse Linked List II.

Time: O(n)   Space: O(1)
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build_list(values):
    # Turns a Python list into a linked list and returns its head
    dummy = ListNode()
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next


def to_list(head):
    # Turns a linked list back into a Python list so I can compare results
    values = []
    while head is not None:
        values.append(head.val)
        head = head.next
    return values


#my code
class Solution:
    def reverseKGroup(self, head, k):
        # Dummy sits before the head, so the first group is handled like every other group
        dummy = ListNode(0, head)
        # The node just before the group I am about to reverse
        group_prev = dummy

        while True:
            # Find the last node of this group, if the group is long enough
            group_end = self.getKth(group_prev, k)
            if group_end is None:
                # Fewer than k nodes left, so they stay as they are
                break

            # The first node after this group, which the group must link to afterwards
            next_group = group_end.next

            # Reverse the group. Starting prev at next_group means the old front
            # automatically ends up pointing to the next group.
            prev = next_group
            curr = group_prev.next
            while curr != next_group:
                following = curr.next
                curr.next = prev
                prev = curr
                curr = following

            # The old front of the group is now its back, and the next group_prev
            old_front = group_prev.next
            # Hook the node before the group up to the new front
            group_prev.next = group_end
            group_prev = old_front

        return dummy.next

    def getKth(self, node, k):
        # Step k nodes forward from node. Returns None if the list runs out first.
        while node is not None and k > 0:
            node = node.next
            k -= 1
        return node


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert to_list(sol.reverseKGroup(build_list([1, 2, 3, 4, 5]), 2)) == [2, 1, 4, 3, 5]
    assert to_list(sol.reverseKGroup(build_list([1, 2, 3, 4, 5]), 3)) == [3, 2, 1, 4, 5]
    # My own extra edge cases
    assert to_list(sol.reverseKGroup(build_list([1, 2, 3]), 1)) == [1, 2, 3]
    assert to_list(sol.reverseKGroup(build_list([1, 2, 3, 4]), 4)) == [4, 3, 2, 1]
    assert to_list(sol.reverseKGroup(build_list([1, 2, 3, 4, 5, 6]), 3)) == [3, 2, 1, 6, 5, 4]
    print("all good")
