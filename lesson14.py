#Depth-First Search (DFS)
#You should learn DFS right after BFS because:
#BFS and DFS are the two fundamental graph search algorithms
#Many AI algorithms are built on top of them
#Robotics exploration systems use DFS-like exploration
#Later algorithms (like A* and Dijkstra) build on these ideas

# What DFS Does
#DFS explores as deep as possible before backtracking.
#Example graph:

#1 —— 2
#|    |
#3 —— 4

#If we start from 1, DFS might visit:
#1 → 2 → 4 → 3
#It keeps going deep before coming back.

# DFS Implementation (Recursive)
def dfs(graph, node, visited=None):
    if visited is None:
        visited = set()

    if node not in visited:
        print(node, end=" ")
        visited.add(node)

        for neighbor in graph[node]:
            dfs(graph, neighbor, visited)

#Run it like this:
dfs( graph, 1) # type: ignore

#Example output:
#1 2 4 3

#Shortest Path Algorithms
#Especially:
#Dijkstra's Algorithm
#This is used in:
#robot navigation
#GPS systems
#network routing
#AI pathfinding
#And after that comes the elite robotics algorithm:
#A* (A-star).

#Your Task
#Using your graph:

graph = {
    1: [2, 3],
    2: [1, 4],
    3: [1, 4],
    4: [2, 3]
}

#Run the DFS function starting from 1.
#Then modify it so it returns a list instead of printing.
#Expected result example:
[1, 2, 4, 3]




