#welcome to Graphs — one of the most important data structures for AI, Robotics, and Machine Learning. 
#Robotics especially uses graphs for:
#Path planning
#Navigation
#Mapping environments
#AI search algorithms

 #What is a Graph?
#A Graph is a collection of nodes (vertices) connected by edges.
#Example:

#A ----- B
#|       |
#|       |
#C ----- D

#Nodes: A, B, C, D
#Edges: connections between them.

 #Real Life Robotics Example
#Imagine a robot moving between rooms.

#Kitchen ---- Living Room
#   |              |
#   |              |
#Bathroom ---- Bedroom

#The robot must find the best path.
#That is solved using Graph Algorithms.
# How We Represent Graphs in Python
#The most common method is Adjacency List.
#Example graph:

#A → B, C
#B → A, D
#C → A, D
#D → B, C

#Python representation:

from collections import deque


graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C"]
}
# Graph Class (Object-Oriented)
#Since you are mastering OOP, we build a Graph class.

class Graph:

    def __init__(self):
        self.graph = {}

    def add_node(self, node):
        if node not in self.graph:
            self.graph[node] = []

    def add_edge(self, node1, node2):
        if node1 not in self.graph:
            self.add_node(node1)
        if node2 not in self.graph:
            self.add_node(node2)

        self.graph[node1].append(node2)
        self.graph[node2].append(node1)

    def show_graph(self):
        for node in self.graph:
            print(node, "->", self.graph[node])
            
# Using the Graph
g = Graph()

g.add_edge("A", "B")
g.add_edge("A", "C")
g.add_edge("B", "D")
g.add_edge("C", "D")

g.show_graph()

#Output:

#A -> ['B', 'C']
#B -> ['A', 'D']
#C -> ['A', 'D']
#D -> ['B', 'C']

# Why Graphs Matter for AI
#Later you will implement:
#Algorithm	Use
##DFS	Explore deep paths
##BFS	Shortest path
##Dijkstra	Best weighted path
##A*	Used in robotics navigation

#Your First Task (Simple)
#Create a graph like this:
#1 — 2
#|   |
#3 — 4

#Write it in Python as a dictionary graph.
graph = {
    1: [2, 3],
    2: [1, 4],
    3: [1, 4],
    4: [2, 3]
} 
  
#Breadth-First Search (BFS)
#BFS explores a graph layer by layer.
#Example starting at 1:

#Start → 1
#Next → 2,3
#Next → 4

#Order visited:

#1 → 2 → 3 → 4
# BFS Implementation in Python
#from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)

#Run it:

#bfs(graph, 1)

#Output:
#1 2 3 4

 #Why BFS is Important
#BFS is used in:
#Robot navigation
#Maze solving
#GPS routing
#Social networks
#AI search systems
#It is one of the most fundamental algorithms in AI.