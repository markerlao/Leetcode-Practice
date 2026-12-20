"""
19. Remove Nth Node From End of List  (Medium)  -  Linked List
https://leetcode.com/problems/remove-nth-node-from-end-of-list/

The problem: Given the head of a linked list and a number n, delete the node that is n places
from the end, and return the head of the list. n is always valid.

TLDR
- Put two pointers n nodes apart, then move them together until the front one falls off the end.
- At that point the back pointer sits right before the node I need to delete.
- Start the back pointer at a dummy node in front of head, so deleting the head itself works the same way.

Key learning points
- Brute force walks the list once to get its length, then walks again to position length - n. That is still O(n), but takes two passes.
- The fixed gap between two pointers turns "n from the end" into "when the front pointer hits the end", so one pass is enough.
- To delete a node I need the node before it, which is why the back pointer starts one step behind at the dummy.
- Edge cases: removing the head (n equals the length) and a single-node list. The dummy handles both, and I return dummy.next, not head.
- The dummy node trick is the same one from Merge Two Sorted Lists. Slow and fast pointers also show up in Linked List Cycle and Reorder List.

Time: O(n), one pass   Space: O(1)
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
    def removeNthFromEnd(self, head, n):
        # Fake node before head, so removing the real head needs no special case
        dummy = ListNode(0, head)
        behind = dummy
        ahead = head

        # Give ahead a head start of n nodes
        for i in range(n):
            ahead = ahead.next

        # Move both until ahead falls off the end. The gap stays the same the whole time
        while ahead is not None:
            behind = behind.next
            ahead = ahead.next

        # behind is now right before the node to delete, so skip over it
        behind.next = behind.next.next

        return dummy.next


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert to_list(sol.removeNthFromEnd(build_list([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert to_list(sol.removeNthFromEnd(build_list([1]), 1)) == []
    assert to_list(sol.removeNthFromEnd(build_list([1, 2]), 1)) == [1]
    # My own extra edge cases
    assert to_list(sol.removeNthFromEnd(build_list([1, 2, 3]), 3)) == [2, 3]
    assert to_list(sol.removeNthFromEnd(build_list([1, 2]), 2)) == [2]
    print("all good")
