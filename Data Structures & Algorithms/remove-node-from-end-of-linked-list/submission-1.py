# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # Get len(linked_list)
        # From head, count to len(linked_list) - n (indexed at 1)
        # Set (len(linked_list) - n + 1).next = None
        # Set (len(linked_list) - n).next to len(linked_list) - n + 2
        count = 0
        count_head = head
        while count_head:
            count += 1
            count_head = count_head.next
        
        # Count to len(linked_list) - n (indexed at 1)
        mid_count_head = head
        mid_count = count - n - 1
        print("mid_count:", mid_count)

        # Handling cases where count == n, causing mid_count = -1
        if mid_count == -1:
            # When count == n, we just remove the first node and return the next node
            return head.next

        while mid_count > 0:
            mid_count_head = mid_count_head.next
            print("mid_count_head.val:", mid_count_head.val)
            mid_count -= 1
        
        # Update next values
        mid_count_next_head = mid_count_head.next
        mid_count_head.next = mid_count_next_head.next
        mid_count_next_head.next = None

        return head