class MinHeap:
    
    def __init__(self):
        self.heap = [0] # Dummy value

    def push(self, val: int) -> None:
        self.heap.append(val)
        self._bubble_up(len(self.heap) -1)


    def pop(self) -> int:
        if len(self.heap) <= 1:
            return -1
        if len(self.heap) == 2:
            return self.heap.pop()
        
        root = self.heap[1]
        self.heap[1] = self.heap.pop()
        self._bubble_down(1)
        return root

    def top(self) -> int:
        if len(self.heap) > 1:
            return self.heap[1]
        else: 
            return -1
        

    def heapify(self, nums: List[int]) -> None:
        self.heap = [0] + nums
        for i in reversed(range(1, len(self.heap) //  2 + 1)):
            self._bubble_down(i)

    
    def _bubble_up(self, index):
        parent = index // 2
        while (index > 1 and self.heap[index] < self.heap[parent]):
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            index = parent
            parent = index // 2

        
    def _bubble_down(self, index):
        left_child = 2 * index 
        while left_child < len(self.heap):
            if left_child + 1 < len(self.heap) and self.heap[left_child + 1] < self.heap[left_child]:
                left_child +=1
            if self.heap[left_child] >= self.heap[index]:
                return

            self.heap[left_child], self.heap[index] = self.heap[index], self.heap[left_child]
            index = left_child
            left_child = 2* index
