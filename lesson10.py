# STACKS (LIFO — Last In, First Out)
#This one is very important in AI, Robotics, and Algorithms.
 #1. What is a Stack?
#A stack works like a stack of plates:
#You put the newest plate on top → push
#You remove only the top plate → pop
#That’s why it’s called:
#Last In → First Out (LIFO)
# 2. Build a Stack Using a Python Class
#Here is the simplest implementation:

class Stack:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        if self.is_empty():
            return "Stack is empty"
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return "Stack is empty"
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def display(self):
        return self.items
    
# 3. Example Usage
s = Stack()
s.push(10)
s.push(20)
s.push(30)

print(s.display())   # [10, 20, 30]
print(s.pop())       # 30
print(s.peek())      # 20

#4. Where Stacks Are Used (Very Important)
#Undo/Redo in apps
#Browser back button
#Function call stack
#Depth-first search (DFS)
#Expression evaluation ((a+b)*(c+d))