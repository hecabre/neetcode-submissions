# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        rev = slow.next
        slow.next = None
        prev = None
        while rev:
            temp = rev.next
            rev.next = prev
            prev = rev
            rev = temp
        slow = head
        rev = prev
        while rev:
            temp1 = slow.next
            temp2 = rev.next
            slow.next = rev
            rev.next = temp1
            slow = temp1
            rev = temp2

            