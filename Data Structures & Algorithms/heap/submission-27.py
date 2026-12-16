class MinHeap:
    
    def __init__(self):
        self.heap = [0]
        

    def push(self, val: int) -> None:
        self.heap.append(val)
        self.bubble_up(len(self.heap) - 1)

    def pop(self) -> int:
        if len(self.heap) <= 1:
            return -1
        if len(self.heap) == 2:
            return self.heap.pop()
        value = self.heap[1]
        self.heap[1] = self.heap.pop()
        self.bubble_down(1)
        return value
        

    def top(self) -> int:
        if len(self.heap) <= 1:
            return -1
        return self.heap[1]
        

    def heapify(self, nums: List[int]) -> None:
        self.heap = [0] + nums
        end = len(self.heap) // 2 + 1

        for i in reversed(range(1, end)):
            self.bubble_down(i)


    def bubble_up(self, child):
        parent = child // 2

        while child > 1 and self.heap[parent] > self.heap[child]:
            self.heap[parent], self.heap[child] = self.heap[child], self.heap[parent]
            child = parent
            parent = child // 2

    
    def bubble_down(self, parent):
        child = parent * 2

        while child < len(self.heap):
            if child + 1 < len(self.heap) and self.heap[child] > self.heap[child + 1]:
                child += 1
            
            if self.heap[child] >= self.heap[parent]:
                break
            
            self.heap[parent], self.heap[child] = self.heap[child], self.heap[parent]
            parent = child
            child = parent * 2
            
        