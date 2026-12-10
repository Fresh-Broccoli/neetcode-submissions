# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Sanity checks
        if head is None:
            return head
        
        previous = None
        current = head
        #next_node = head.next

        while current is not None:
            current.next, current, previous = previous, current.next, current
        
        return previous