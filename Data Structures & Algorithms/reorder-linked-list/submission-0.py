# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        stack = []
        nodes = head
        while head:
            stack.append(head)
            head = head.next
        left = 0
        right = len(stack) - 1
        dummy = ListNode(0)
        node = dummy
        while left <= right:
            if left == right:
                node.next = stack[left]
                node = node.next
                break
            node.next = stack[left]
            node = node.next
            node.next = stack[right]
            node = node.next
            right -= 1
            left += 1
        node.next = None
        node = node.next