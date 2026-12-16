# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeKLists(
        self,
        lists: List[Optional[ListNode]]
    ) -> Optional[ListNode]:

        class MinHeap:
            def __init__(self, lst: List[ListNode]):
                self.min_heap = []

                for node in lst:
                    if node is not None:
                        self.insert(node)

            def __len__(self):
                return len(self.min_heap)

            def min(self) -> ListNode:
                return self.min_heap[0]

            def insert(self, node: ListNode):
                # Complexity: O(log n)
                self.min_heap.append(node)

                current_node_index = len(self.min_heap) - 1

                while current_node_index > 0:
                    parent_node_index = (current_node_index - 1) // 2

                    # Min heap:
                    # stop if parent <= current
                    if (
                        self.min_heap[parent_node_index].val
                        <= self.min_heap[current_node_index].val
                    ):
                        break

                    # Otherwise bubble current node upward
                    self.min_heap[current_node_index], self.min_heap[parent_node_index] = (
                        self.min_heap[parent_node_index],
                        self.min_heap[current_node_index],
                    )

                    current_node_index = parent_node_index

            def pop_min(self) -> ListNode:
                # Complexity: O(log n)

                # Move minimum to the end
                self.min_heap[0], self.min_heap[-1] = (
                    self.min_heap[-1],
                    self.min_heap[0],
                )

                min_node = self.min_heap.pop()

                # Heap might now be empty
                if not self.min_heap:
                    return min_node

                current_node_index = 0

                while True:
                    left_child_index = 2 * current_node_index + 1
                    right_child_index = 2 * current_node_index + 2

                    # No children
                    if left_child_index >= len(self.min_heap):
                        break

                    # Assume left child is smaller
                    smaller_child_index = left_child_index

                    # If right exists and is smaller, use right
                    if (
                        right_child_index < len(self.min_heap)
                        and self.min_heap[right_child_index].val
                        < self.min_heap[left_child_index].val
                    ):
                        smaller_child_index = right_child_index

                    # Heap property already satisfied
                    if (
                        self.min_heap[current_node_index].val
                        <= self.min_heap[smaller_child_index].val
                    ):
                        break

                    # Bubble downward
                    self.min_heap[current_node_index], self.min_heap[smaller_child_index] = (
                        self.min_heap[smaller_child_index],
                        self.min_heap[current_node_index],
                    )

                    current_node_index = smaller_child_index

                return min_node

        # Remove empty linked lists
        heads = [node for node in lists if node is not None]

        if not heads:
            return None

        heap = MinHeap(heads)
        #print([node.val for node in heap.min_heap])
        output_node = heap.pop_min()

        current_node = output_node

        # After popping, we will need to append to the min heap with the next node
        if current_node.next:
            heap.insert(current_node.next)
        #print([node.val for node in heap.min_heap])

        while len(heap) > 0:
            next_node = heap.pop_min()
            current_node.next = next_node

            # Update heap with the node after next_node
            if next_node.next:
                heap.insert(next_node.next)

            current_node = next_node
        return output_node

