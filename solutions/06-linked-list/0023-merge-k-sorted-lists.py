"""
23. Merge k Sorted Lists  (Hard)  -  Linked List
https://leetcode.com/problems/merge-k-sorted-lists/

The problem: I get an array of k linked lists, each already sorted in ascending order.
I have to combine them all into one sorted linked list and return its head.

TLDR
- I already know how to merge two sorted lists in one pass, so I reuse that.
- Merge the lists in pairs: k lists become k/2, then k/4, and so on until one is left.
- Every node gets touched once per round and there are only log k rounds, so it is O(N log k).

Key learning points
- Brute force dumps every value into a Python list, sorts it and rebuilds. That is O(N log N) and ignores that each list is sorted.
- Merging the lists one by one into a growing result is O(N * k), because the front of the result gets re-walked every time.
- Pairing them up (divide and conquer) keeps each merge balanced. It is the same idea as merge sort, just on whole lists.
- The other optimal version uses a min-heap (heapq) of the k front nodes and pops the smallest each time. Also O(N log k).
- Edge cases: an empty array of lists, and lists that are themselves empty. Both fall out naturally.

Time: O(N log k), N = total nodes, k = number of lists   Space: O(k) for the list of heads each round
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
    def mergeKLists(self, lists):
        # Nothing to merge
        if len(lists) == 0:
            return None

        # Keep pairing lists up until only one is left
        while len(lists) > 1:
            merged = []
            for i in range(0, len(lists), 2):
                first = lists[i]
                # An odd list out has no partner this round, so it merges with an empty list
                second = None
                if i + 1 < len(lists):
                    second = lists[i + 1]
                merged.append(self.mergeTwo(first, second))
            lists = merged

        return lists[0]

    def mergeTwo(self, list1, list2):
        # Same merge as Merge Two Sorted Lists
        dummy = ListNode()
        tail = dummy

        # Take the smaller front node while both lists still have nodes
        while list1 is not None and list2 is not None:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next

        # Whatever is left is already sorted, so attach it in one go
        if list1 is not None:
            tail.next = list1
        else:
            tail.next = list2

        return dummy.next


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    lists = [build_list([1, 4, 5]), build_list([1, 3, 4]), build_list([2, 6])]
    assert to_list(sol.mergeKLists(lists)) == [1, 1, 2, 3, 4, 4, 5, 6]
    assert to_list(sol.mergeKLists([])) == []
    assert to_list(sol.mergeKLists([build_list([])])) == []
    # My own extra edge cases
    lists = [build_list([]), build_list([-2, 7]), build_list([]), build_list([0])]
    assert to_list(sol.mergeKLists(lists)) == [-2, 0, 7]
    lists = [build_list([3]), build_list([2]), build_list([1]), build_list([1]), build_list([5])]
    assert to_list(sol.mergeKLists(lists)) == [1, 1, 2, 3, 5]
    print("all good")
