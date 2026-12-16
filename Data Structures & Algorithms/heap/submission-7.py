class MinHeap:
    
    def __init__(self):
        self.heap = [0]

    def push(self, val: int) -> None:

        # Append the value to the end of the heap. This assumes that this is the biggest value
        # Then, we bubble the value up to fix our assumption.
        
        self.heap.append(val)
        # Last value was placed at index len(self.heap) - 1
        self._bubble_up(len(self.heap) - 1)

    def pop(self) -> int:
        # Save the smallest value in a variable to be returned.
        # Then, replace the root with the latest value of the array (pop the array)
        # And make bigger values sink.
        
        if len(self.heap) <= 1:
            return -1
        if len(self.heap) == 2:
            return self.heap.pop()

        value = self.heap[1]
        self.heap[1] = self.heap.pop()
        self._bubble_down(1)
        return value
        

    def top(self) -> int:
        if len(self.heap) <= 1:
            return -1

        return self.heap[1]
        

    def heapify(self, nums: List[int]) -> None:
        self.heap = [0] + nums

        # We can ignore the last level of the heap tree
        # Roughly, the last level of the heap tree has
        # half of the values of the whole tree + 1
        for i in reversed(range(1, (len(self.heap) - 1) // 2 + 1)):
            self._bubble_down(i)
        
    def _bubble_up(self, index):
        parent = index // 2

        while index > 1 and self.heap[parent] > self.heap[index]:
            self.heap[parent], self.heap[index] = self.heap[index], self.heap[parent]
            index = parent
            parent = index // 2

    def _bubble_down(self, index):
        child = 2 * index # start at the left

        while child < len(self.heap):
            if child + 1 < len(self.heap) and self.heap[child + 1] < self.heap[child]:
                child += 1
            
            if self.heap[child] >= self.heap[index]:
                return
            
            self.heap[child], self.heap[index] = self.heap[index], self.heap[child]
            index = child
            child = index * 2




    