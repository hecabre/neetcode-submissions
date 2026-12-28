# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        node = ListNode()
        dummy = node
        current = head
        length = 0
        while current:
            current = current.next
            length += 1
        current = head
        counter = 0
        del_node = length - n
        temp = None
        while current:
            counter += 1
            print(counter)
            if length == 1 and n == 1:
                dummy.next = temp
                dummy = dummy.next
                return dummy
            if counter == del_node + 1:
                print(f"Nodo borrado: {current.val}")
                current = current.next
                continue         
            dummy.next = current
            dummy = dummy.next
            current = current.next
        dummy.next = None
        dummy = dummy.next
        return node.next
        