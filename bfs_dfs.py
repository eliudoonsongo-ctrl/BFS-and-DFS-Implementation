"""
BFS and DFS on a small graph.
BFS uses a QUEUE (first in, first out).
DFS uses a STACK (last in, first out).
"""

from collections import deque  # deque = a queue that is fast at both ends

# The graph: each node maps to the list of its neighbours.
graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": [],
    "F": [],
}


def bfs(graph, start):
    """Visit nodes level by level. Returns the visit order."""
    visited = {start}          # a set: remembers nodes already seen
    queue = deque([start])     # line of nodes waiting their turn
    order = []

    while queue:                       # while the line is not empty
        node = queue.popleft()         # take from the FRONT
        order.append(node)
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)  # join the BACK
    return order


def dfs(graph, start):
    """Go as deep as possible, then back up. Returns the visit order."""
    visited = {start}
    stack = [start]            # a plain list used as a stack
    order = []

    while stack:
        node = stack.pop()             # take from the TOP
        order.append(node)
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                stack.append(neighbour)  # push on TOP
    return order


if __name__ == "__main__":
    print("BFS from A:", bfs(graph, "A"))  # expect A B C D E F
    print("DFS from A:", dfs(graph, "A"))  # expect A C F B E D
