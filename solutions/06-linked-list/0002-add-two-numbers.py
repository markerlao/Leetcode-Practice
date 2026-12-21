"""
2. Add Two Numbers  (Medium)  -  Linked List
https://leetcode.com/problems/add-two-numbers/

The problem: Two non-negative numbers are stored as linked lists, one digit per node, with the
ones digit first. I add them together and return the sum as a linked list in the same reversed form.

TLDR
- The digits are already in reverse order, which is exactly the order I add numbers by hand.
- Walk both lists together, adding the two digits plus the carry. Write total % 10, carry total // 10.
- Keep going while either list has nodes left or there is still a carry.

Key learning points
- Converting both lists to integers, adding, and converting back works in Python, but it dodges the point of the problem. In most languages the numbers would overflow.
- A dummy head node means I never need a special case for creating the first node of the answer.
- The loop condition must include the carry. Otherwise 5 + 5 returns [0] instead of [0, 1].
- Lists of different lengths are fine: a missing node just counts as the digit 0.
- The same digit-by-digit carry logic shows up in Plus One, Add Binary and Multiply Strings.

Time: O(max(m, n))   Space: O(1) extra, not counting the answer list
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
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode()  # Placeholder in front of the answer, so the first node is not a special case
        tail = dummy
        carry = 0

        # Keep going while there are digits left or a carry still needs writing
        while l1 is not None or l2 is not None or carry != 0:
            # A list that has run out counts as the digit 0
            digit1 = 0
            if l1 is not None:
                digit1 = l1.val
                l1 = l1.next
            digit2 = 0
            if l2 is not None:
                digit2 = l2.val
                l2 = l2.next

            total = digit1 + digit2 + carry
            carry = total // 10  # Anything 10 or above carries into the next digit
            tail.next = ListNode(total % 10)  # Only the ones digit stays in this position
            tail = tail.next

        return dummy.next


if __name__ == "__main__":
    sol = Solution()
    # Examples from the LeetCode problem
    assert to_list(sol.addTwoNumbers(build_list([2, 4, 3]), build_list([5, 6, 4]))) == [7, 0, 8]
    assert to_list(sol.addTwoNumbers(build_list([0]), build_list([0]))) == [0]
    assert to_list(sol.addTwoNumbers(build_list([9, 9, 9, 9, 9, 9, 9]), build_list([9, 9, 9, 9]))) == [8, 9, 9, 9, 0, 0, 0, 1]
    # My own extra edge cases
    assert to_list(sol.addTwoNumbers(build_list([5]), build_list([5]))) == [0, 1]
    assert to_list(sol.addTwoNumbers(build_list([1]), build_list([9, 9]))) == [0, 0, 1]
    print("all good")
