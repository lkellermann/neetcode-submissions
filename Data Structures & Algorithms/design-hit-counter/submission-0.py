class HitCounter:

    def __init__(self):
        self.hits = deque()
        self.count = 0
        

    def hit(self, timestamp: int) -> None:
        if self.hits and self.hits[-1][0] == timestamp:
            self.hits[-1][1] += 1
        else:
            self.hits.append([timestamp, 1])
        self.count += 1

    def getHits(self, timestamp: int) -> int:
        while self.hits and (timestamp - self.hits[0][0]) >= 300:
            self.count -= self.hits.popleft()[1]
        return self.count



# Your HitCounter object will be instantiated and called as such:
# obj = HitCounter()
# obj.hit(timestamp)
# param_2 = obj.getHits(timestamp)
