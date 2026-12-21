# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        nodes = {}
        while head:
            if head.val not in nodes:
                nodes[head.val] = head
                head = head.next
            else:
                if not head.next:
                    return False
                return True
        return False