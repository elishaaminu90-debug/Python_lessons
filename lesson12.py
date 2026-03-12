#TREES (Level 4 — Major Structure)
#Search Algorithms
#File systems
#Game AI
#Pathfinding (like in robotics)
#Let’s start simple → then go deeper.

# 1. What is a Tree?
#A tree is a structure where each element (called a node) has:
#A value
#A reference to left child
#A reference to right child
#A basic Binary Tree Node:

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        
# 2. Binary Tree Example
#Let’s create this tree:
    #  10
    # /  \
    #5    15
root = Node(10)
root.left = Node(5)
root.right = Node(15)
# 3. Tree Traversal (VERY IMPORTANT)
#There are 3 classic traversal methods:
#A. In-order (Left → Root → Right)
#Used in: Binary Search Trees

def inorder(node):
    if node:
        inorder(node.left)
        print(node.value, end=" ")
        inorder(node.right)
        
#Pre-order (Root → Left → Right)
#Used in: Copying trees

def preorder(node):
    if node:
        print(node.value, end=" ")
        preorder(node.left)
        preorder(node.right)
        
# Post-order (Left → Right → Root)
#Used in: Deleting trees

def postorder(node):
    if node:
        postorder(node.left)
        postorder(node.right)
        print(node.value, end=" ")
        
#Example Output
#For the tree:

  #    10
   #  /  \
   # 5    15

#In-order: 5 10 15

#Pre-order: 10 5 15

#Post-order: 5 15 10

#We will cover:
 #Binary Search Trees (BST)
 #Insertion, Searching, Deletion
# Balanced Trees (AVL)
# Why Trees matter in AI

#Let's begin.
# 1. Binary Search Tree (BST)
#A BST is a special tree where:
#Left child  <  Root  <  Right child
#This makes searching VERY fast.

#BST Node Class
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        
# 2. BST Insertion (Very Important)
#Insert values while maintaining BST rules.

def insert(root, value):
    if root is None:
        return Node(value)

    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)

    return root

# 3. BST Search

def search(root, value):
    if root is None:
        return False
    if root.value == value:
        return True
    if value < root.value:
        return search(root.left, value)
    return search(root.right, value)

#4. BST Deletion (Hardest Part but you will learn it)
#Deleting a node has 3 cases:
#Case 1: No child
# delete directly
#Case 2: One child
 #replace with the child
#Case 3: Two children
# Replace with in-order successor
#Full deletion code:

def delete(root, value):
    if root is None:
        return root

    if value < root.value:
        root.left = delete(root.left, value)
    elif value > root.value:
        root.right = delete(root.right, value)

    else:  # node found
        # Case 1: No child
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left

        # Case 3: Two children
        min_val = find_min(root.right)
        root.value = min_val
        root.right = delete(root.right, min_val)

    return root


def find_min(node):
    while node.left:
        node = node.left
    return node.value

#5. Build a BST Example
#Insert the values:
#10, 5, 15, 3, 7, 12, 20
#Try searching for:
#7 → True
#100 → False
#Try deleting:
#delete 10 (root)
#delete 5

#6. Why BST is important in AI & Robotics
#Decision Trees are stored as BST-like structures
#Pathfinding (A*, DFS, BFS) uses tree expansions
#Symbolic AI uses tree search
#Game AI (chess, tic-tac-toe) uses tree exploration
#Memory-efficient data access
#Faster searching than arrays