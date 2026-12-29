# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        ac = 0
        node = ListNode()
        dummy = node
        while l1 or l2 or ac:
            num1 = l1.val if l1 else 0 
            num2 = l2.val if l2 else 0 
            val = num1 + num2 + ac
            ac = val // 10
            val = val % 10
            dummy.next = ListNode(val)
            
            dummy = dummy.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        return node.next

   
