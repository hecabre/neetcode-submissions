"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        nodes = {}
        current = head
        
        while current:
            node = Node(current.val)
            aux = node
            aux.val = current.val
            nodes[current] = aux
            current = current.next
        
        current = head

        while current:
            if current.random in nodes:
                nodes[current].random = nodes[current.random]
            else:
                nodes[current].random = None
            if current.next in nodes:
                nodes[current].next = nodes[current.next]
            else:
                nodes[current].next = None
            current = current.next


        return nodes.get(head)