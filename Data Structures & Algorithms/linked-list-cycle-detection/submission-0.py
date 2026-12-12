# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # Sanity checks:
        if head is None:
            return False

        # Use 2 pointers solution where we have a fast pointer
        # and a slow pointer. The fast pointer traverses 2 steps
        # for each step the slow pointer takes.
        # If any pointer points to a None, we end the loops and
        # return False. However, if the slow pointer ever catches
        # up to the fast pointer, we know that there's a loop (by
        # comparing the two pointers) and can return True

        # Start two pointers at head
        fast, slow = head, head

        while True:
            #print("slow val:", slow.val)
            # Traverse fast pointer twice:
            for _ in range(2):
                fast = fast.next
                #print("fast val:", fast.val)
                if fast == slow:
                    return True
                if fast is None:
                    return False
            slow = slow.next