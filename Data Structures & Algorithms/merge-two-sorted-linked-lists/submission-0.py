# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(
        self,
        list1: Optional[ListNode],
        list2: Optional[ListNode]
    ) -> Optional[ListNode]:

        # Sanity checks
        if list1 is None:
            return list2

        if list2 is None:
            return list1

        # Determine the output head
        if list1.val <= list2.val:
            output = list1
            list1 = list1.next
        else:
            output = list2
            list2 = list2.next

        # `current` represents the last node we've added
        # to the merged linked list.
        current = output

        while list1 is not None and list2 is not None:
            if list1.val <= list2.val:
                current.next = list1
                list1 = list1.next
            else:
                current.next = list2
                list2 = list2.next

            current = current.next

        # At least one list is now exhausted.
        # Attach the remainder of the other list.
        if list1 is not None:
            current.next = list1
        else:
            current.next = list2

        return output