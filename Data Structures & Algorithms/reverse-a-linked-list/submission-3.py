# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        start = None
        current = head #Nodo inicial
        # 0 1 2 3 => 0 - 1 | 1 - 2 | 2 - 3 | 3 - null
        # 3 2 1 0 => 3 - 2 | 2 - 1 | 1 - 0 | 0 - null
        """
        si lo que tengo atras es null no hago nada solo guardo valor
        """
        while current:
            temp = current.next # Guardamos la referencia al siguiete nodo
            current.next = start # El siguiente nodo tiene la referencia None
            start = current # La referencia none se actualiza por el valor de 0
            current = temp # El nodo current ahora es el siguiente que guardamos

          
        return start
        

        

            
