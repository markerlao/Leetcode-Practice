"""
143. Reorder List  (Medium)  -  Linked List
https://leetcode.com/problems/reorder-list/

The problem: Given the head of a linked list L0 -> L1 -> ... -> Ln, rearrange it in place to
L0 -> Ln -> L1 -> Ln-1 -> L2 -> ..., alternating between the front and the back. I change the
links, not the values, and return nothing.

TLDR
- Find the middle with slow and fast pointers, then cut the list into a front half and a back half.
- Reverse the back half, so its first node is the original last node.
- Weave the two halves together, taking one node from the front, then one from the back.

Key learning points
- Brute force copies every node into a Python list, then uses two indices from both ends to relink them. That is O(n) time but O(n) extra space.
- The optimal version is three problems I already know glued together: middle of the list, Reverse Linked List, and a merge like Merge Two Sorted Lists.
- Starting fast at head.next makes slow stop at the end of the front half, so the front half is the same length or one longer. The extra middle node ends up last, which is what the problem wants.
- I must cut the link (slow.next = None) before reversing, otherwise the front half still points into the back half and I build a cycle.
- Edge cases: one or two nodes. The back half is empty or a single node, and the weave loop handles it without special cases.

Time: O(n)   Space: O(1), since I only move pointers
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
    def reorderList(self, head):
        # Step 1: find the middle. Fast moves two steps for every one step of slow
        slow = head
        fast = head.next
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next

        # Step 2: cut the list in two, and reverse the back half
        second = slow.next
        slow.next = None  # The front half must end here, otherwise I get a cycle
        prev = None
        while second is not None:
            next_node = second.next
            second.next = prev
            prev = second
            second = next_node
        second = prev  # Head of the reversed back half, i.e. the original last node

        # Step 3: weave the halves together, one front node then one back node
        first = head
        while second is not None:
            first_next = first.next
            second_next = second.next
            first.next = second
            second.next = first_next
            first = first_next
            second = second_next


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    head = build_list([1, 2, 3, 4])
    sol.reorderList(head)
    assert to_list(head) == [1, 4, 2, 3]
    head = build_list([1, 2, 3, 4, 5])
    sol.reorderList(head)
    assert to_list(head) == [1, 5, 2, 4, 3]
    # My own extra edge cases
    head = build_list([1])
    sol.reorderList(head)
    assert to_list(head) == [1]
    head = build_list([1, 2])
    sol.reorderList(head)
    assert to_list(head) == [1, 2]
    head = build_list([1, 2, 3, 4, 5, 6])
    sol.reorderList(head)
    assert to_list(head) == [1, 6, 2, 5, 3, 4]
    print("all good")
