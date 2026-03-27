class MyQueue:
    def __init__(self):
        self.s1 = []
        self.s2 = []
    # enqueue
    def push(self, x):
        self.s1.append(x)
    # dequeue
    def pop(self):
        if not self.s2:
            while self.s1:
                self.s2.append(self.s1.pop())
        return self.s2.pop()
    # peek front
    def peek(self):
        if not self.s2:
            while self.s1:
                self.s2.append(self.s1.pop())
        return self.s2[-1]

    # check empty
    def empty(self):
        return not self.s1 and not self.s2
q = MyQueue()
q.push(1)
q.push(2)
q.push(3)


# reverse queue
from collections import deque

def reverse_queue(q):
    if not q:
        return 
    x = q.popleft()
    reverse_queue(q)
    q.append(x)

q = deque([1,2,3,4])
reverse_queue(q)
print(q)