# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        if head is None:
            return head
        previous = None
        current = head

        while current is not None:
            next_node = current.next
            current.next = previous
            #next_node.next = current
            previous = current
            current = next_node
        return previous

        