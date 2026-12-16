class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None

class Deque:
    
    def __init__(self):
        ## Create two dummy nodes
        self.head = Node(-1)
        self.tail = Node(-1)
        self.head.next = self.tail
        self.tail.prev = self.head



    def isEmpty(self) -> bool:
        return self.head.next == self.tail

    def append(self, value: int) -> None:
        new = Node(value)
        last = self.tail.prev

        last.next = new
        self.tail.prev = new

        new.next = self.tail
        new.prev = last
        


    def appendleft(self, value: int) -> None:
        new = Node(value)
        first = self.head.next

        first.prev = new
        self.head.next = new

        new.prev = self.head
        new.next = first
                

#    def pop(self) -> int:
#        if self.isEmpty():
#            return -1
        
#        target_node = self.tail.prev
#        value = target_node.value
#        prev_node = target_node.prev

#        prev_node.next = self.tail
#        self.tail.prev = prev_node

#        return value
    def pop(self) -> int:

        if self.isEmpty():
            return -1

        target = self.tail.prev
        prev = target.prev

        value = target.value

        prev.next = self.tail
        self.tail.prev = prev

        return value

    def popleft(self) -> int:
        if self.isEmpty():
            return -1

        target = self.head.next
        next = target.next

        value = target.value

        next.prev = self.head
        self.head.next = next

        return value

    #def popleft(self) -> int:

     #   if self.isEmpty():
     #       return -1

     #   target_node = self.head.next
     #   value = target_node.value

     #   next_node = target_node.next

      #  self.head.next = next_node
     #   next_node.prev = self.head

      #  return value