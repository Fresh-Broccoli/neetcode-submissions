# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # Sanity checks:
        # If list1 list is empty
        if list1 is None:
            return list2
        if list2 is None:
            return list1
        
        # Figure out which head to return, requires first head comparison
        if list1.val > list2.val:
            output = list2
            list2 = list2.next
        else:
            output = list1
            list1 = list1.next
        
        # Define a current node for keeping track of the last node of the sorted list
        # In the while loop, we will modify the next value of current
        current = output

        # Start while loop, conditioned on both list1 and list2 not being nulls
        while list1 is not None and list2 is not None:
            # Compare head values
            # Things to do after comparison:
                # 1. set current.next to the smaller head
                # 2. point current to the smaller head
                # 3. update the smaller head to the next head
            if list1.val > list2.val:
                current.next = list2
                current = list2
                list2 = list2.next
            else:
                current.next = list1
                current = list1
                list1 = list1.next

        # Once we're outside the loop, we need to check which list is None, then point the
        # next of current to it
        # 1: [2], 2: [1,3]
        if list1 is None:
            current.next = list2
        if list2 is None:
            current.next = list1

        return output