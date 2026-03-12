#LEVEL 4 ROADMAP (oop + data structures + algorithms)
#from queue import Queue
#We will cover:
#Linked List (most important)
#Stack (LIFO)
#Queue (FIFO)
#Tree (parent → children)
#Graph (nodes + connections)
#Algorithms using them
#Mini-Projects for each
#But we start with the easiest:

#LINKED LISTS
 #LESSON 1: LINKED LIST (OOP VERSION)
# What is a Linked List?

#A linked list is like a chain of nodes, each node holding:
#data
#pointer to next node
#Unlike Python lists, linked lists do not store items next to each other in memory.
 #STEP 1 — Create Node Class
#Here is the simplest version:

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

#Every node knows:
#its value
#the next node

# 2 — Create LinkedList Class
class LinkedList:
    def __init__(self):
        self.head = None

#Head = first node.

# STEP 3 — Add nodes to the list
def append(self, value):
        new_node = Node(value)

        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node
        
#STEP 4 — Print the list

def display(self):
    current = self.head
    while current:
            print(current.value, end=" -> ")
            current = current.next
    print("None")
        
# FULL WORKING LINKED LIST CODE
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        new_node = Node(value)

        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node

    def display(self):
        current = self.head
        while current:
            print(current.value, end=" -> ")
            current = current.next
        print("None")


# TEST
ll = LinkedList()
ll.append(10)
ll.append(20)
ll.append(30)

ll.display()  # Output: 10 -> 20 -> 30 -> None

#We will build a complete Linked List class with:
# Insert at Head
# Insert at Tail
# Insert at Any Position
# Delete a Node
#Search for a Value
# Print/List the Linked List

#This is how real data structures are built.

# 1. Start With the Node Class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
# 2. Build the LinkedList Class
class LinkedList:
    def __init__(self):
        self.head = None
# 3. Insert at the Beginning
    def insert_head(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
#4. Insert at the End
    def insert_tail(self, data):
        new_node = Node(data)

        if not self.head:
            self.head = new_node
            return

        curr = self.head
        while curr.next:
            curr = curr.next

        curr.next = new_node
        
# 5. Insert at a Specific Position
#(Position starts at 0)
    def insert_at(self, data, pos):
        if pos == 0:
            return self.insert_head(data)

        new_node = Node(data)
        curr = self.head
        index = 0

        while curr and index < pos - 1:
            curr = curr.next
            index += 1

        if not curr:
            return "Position out of range"

        new_node.next = curr.next
        curr.next = new_node
        
# 6. Delete a Node by Value
    def delete(self, data):
        if not self.head:
            return "List is empty"

        if self.head.data == data:
            self.head = self.head.next
            return "Deleted"

        curr = self.head
        while curr.next and curr.next.data != data:
            curr = curr.next

        if not curr.next:
            return "Value not found"

        curr.next = curr.next.next
        return "Deleted"
    
# 7. Search for a Value
    def search(self, target):
        curr = self.head
        pos = 0

        while curr:
            if curr.data == target:
                return f"Found at position {pos}"
            curr = curr.next
            pos += 1

        return "Not found"
    
#8. Display the Linked List
    def display(self):
        curr = self.head
        values = []

        while curr:
            values.append(str(curr.data))
            curr = curr.next

        return " -> ".join(values)
    
# 9. Full Working Example
# Create Linked List
lst = LinkedList()

lst.insert_head(10)
lst.insert_tail(20)
lst.insert_tail(30)
lst.insert_at(15, 1)

print(lst.display())     # 10 -> 15 -> 20 -> 30
print(lst.search(20))    # Found at position 2

lst.delete(15)
print(lst.display())     # 10 -> 20 -> 30
print(lst.search(15))    # Not found
