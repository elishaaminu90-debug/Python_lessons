#QUEUES (FIFO — First In, First Out)
#Queues work exactly like people waiting in line:
#First person to enter the queue → first person served
#Last person to enter → last served
#This is why queues are:
#FIFO: First In → First Out
# 1. Build a Queue Class
class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, value):   # Add to the end
        self.items.append(value)

    def dequeue(self):          # Remove from the front
        if self.is_empty():
            return "Queue is empty"
        return self.items.pop(0)

    def peek(self):
        if self.is_empty():
            return "Queue is empty"
        return self.items[0]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def display(self):
        return self.items
    
# 2. Example
q = Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

print(q.display())   # [10, 20, 30]
print(q.dequeue())   # 10
print(q.peek())      # 20

#3. Where Queues Are Used (very important for Robotics, AI & OS)
#Task scheduling
#Robotics motion commands
#CPU job scheduling
#Network message buffers
#Real-time sensor data streaming
#Breadth-first search (BFS)
#AI search algorithms