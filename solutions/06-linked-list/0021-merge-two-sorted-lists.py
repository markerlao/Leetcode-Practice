"""
21. Merge Two Sorted Lists  (Easy)  -  Linked List
https://leetcode.com/problems/merge-two-sorted-lists/

The problem: Given the heads of two sorted linked lists, join them into one sorted list
by splicing their nodes together, and return its head.

TLDR
- Compare the front nodes of both lists and attach the smaller one to the result.
- A dummy node in front of the result means I never have to special-case the first node.
- When one list runs out, the other is already sorted, so I attach the rest of it in one go.

Key learning points
- Brute force collects every value, sorts them and builds a new list. That is O((m + n) log(m + n)) and ignores that both lists are already sorted.
- This is the merge step of merge sort. Two sorted inputs can always be merged in one linear pass.
- The dummy node trick removes the "is the result empty yet?" check. I return dummy.next at the end.
- Edge cases: one or both lists empty. The leftover attach at the end handles them.
- The same merge comes back in Merge k Sorted Lists and in Sort List (merge sort on a linked list).

Time: O(m + n)   Space: O(1), since I reuse the existing nodes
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
    def mergeTwoLists(self, list1, list2):
        # Fake starting node, so the real result always starts at dummy.next
        dummy = ListNode()
        tail = dummy  # The last node of the merged list so far

        # Keep taking the smaller front node while both lists still have nodes
        while list1 is not None and list2 is not None:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next

        # At most one list has nodes left, and they are already sorted
        if list1 is not None:
            tail.next = list1
        else:
            tail.next = list2

        return dummy.next


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert to_list(sol.mergeTwoLists(build_list([1, 2, 4]), build_list([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    assert to_list(sol.mergeTwoLists(build_list([]), build_list([]))) == []
    assert to_list(sol.mergeTwoLists(build_list([]), build_list([0]))) == [0]
    # My own extra edge cases
    assert to_list(sol.mergeTwoLists(build_list([5, 6, 7]), build_list([1, 2]))) == [1, 2, 5, 6, 7]
    assert to_list(sol.mergeTwoLists(build_list([-3, 0]), build_list([-3, 10]))) == [-3, -3, 0, 10]
    print("all good")
