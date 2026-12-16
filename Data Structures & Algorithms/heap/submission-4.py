class MinHeap:
    
    def __init__(self):
        # Initialize with a dummy node.
        self.heap = [0]
        
        # Root Node Index = 1
        # Parent Node:  index // 2
        # Left child index: 2 * parent node index
        # Right child index:  2 * parent node index + 1

    def push(self, val: int) -> None:
        # Add a value to the heap.
        # It means append a value at the end of the tree
        # while preserving the structure
        self.heap.append(val)
        # call to method to preserve the structure
        index = len(self.heap) - 1
        self._bubble_up(index)

    def pop(self) -> int:
        # Removes a value out of the tree
        # Show it.
        # Preserve properties.

        # Tree must be not-empty:
        if len(self.heap) <= 1:
            return -1
        
        # If three has only one node (in addition to the dummy node):
        if len(self.heap) == 2:
            return self.heap.pop()
        
        # For bigger trees, we must store the value to return
        root = self.heap[1]
        
        # Remove it (now the heap[1] is empty)
        self.heap[1] = self.heap.pop()

        # Rebalance:
        self._bubble_down(1)
        return root

    def top(self) -> int:
        # Retrieves smaller value without removing it:
        # if tree is empty (has only the dummy node):
        if len(self.heap) <= 1:
            return -1
        return self.heap[1]
        
    def heapify(self, nums: List[int]) -> None:
        # Build a minimum heap from any list of integers.
        self.heap = [0] + nums
        cur = (len(self.heap) - 1) // 2
        while cur > 0:
            self._bubble_down(cur)
            cur -= 1
    
    def _bubble_up(self, index):
        parent = index // 2
        
        while index > 1 and self.heap[parent] > self.heap[index]:
            curr_parent_val = self.heap[parent]
            self.heap[parent] = self.heap[index]
            self.heap[index] = curr_parent_val

            # update value
            index = parent
            parent = index // 2
            
    def _bubble_down(self, index):
        curr_child = 2 * index

        while curr_child < len(self.heap):
            # If the node next to the child node exist and is smaller than the current child node:
            if curr_child + 1 < len(self.heap) and self.heap[curr_child + 1] < self.heap[curr_child]:
                curr_child += 1
            
            # If the child value is bigger than the value in the index we are removing, we can stop.
            if self.heap[curr_child] >= self.heap[index]:
                break

            temp = self.heap[curr_child]
            self.heap[curr_child] = self.heap[index]
            self.heap[index] = temp

            index = curr_child
            curr_child = 2 * index