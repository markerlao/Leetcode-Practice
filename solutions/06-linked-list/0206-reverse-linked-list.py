"""
206. Reverse Linked List  (Easy)  -  Linked List
https://leetcode.com/problems/reverse-linked-list/

The problem: Given the head of a singly linked list, reverse it and return the new head.

TLDR
- Walk the list once and flip each node's next pointer so it points backwards.
- Keep three pointers: prev (the reversed part so far), curr (the node I'm flipping) and nxt (the rest of the list).
- Save curr.next before flipping, otherwise I lose the rest of the list.

Key learning points
- Brute force copies the values into a list and rebuilds the linked list backwards, which costs O(n) extra space.
- The iterative prev/curr swap is the standard pattern. It runs in O(1) space and is worth knowing by heart.
- A recursive version also works, but it uses O(n) call stack space and can hit Python's recursion limit on long lists.
- Edge cases: an empty list or a single node. Both work without special handling, since the loop just doesn't run or runs once.
- Reversing a list (or part of one) comes back in Reorder List, Palindrome Linked List and Reverse Nodes in k-Group.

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
    def reverseList(self, head):
        prev = None  # The head of the part I have already reversed
        curr = head

        while curr is not None:
            # Save the rest of the list before I break the link
            nxt = curr.next
            # Point this node backwards
            curr.next = prev
            # Move both pointers one step forward
            prev = curr
            curr = nxt

        # When curr runs off the end, prev is the old tail, which is the new head
        return prev


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert to_list(sol.reverseList(build_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(sol.reverseList(build_list([1, 2]))) == [2, 1]
    assert to_list(sol.reverseList(build_list([]))) == []
    # My own extra edge cases
    assert to_list(sol.reverseList(build_list([7]))) == [7]
    assert to_list(sol.reverseList(build_list([1, 1, 2]))) == [2, 1, 1]
    print("all good")
