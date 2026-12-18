# BFS and DFS in Python

A small learning project showing two ways to walk through a graph.

## The graph

```
      A
     / \
    B   C
   / \   \
  D   E   F
```

## What each one does

| | BFS (Breadth-First) | DFS (Depth-First) |
|---|---|---|
| Idea | Level by level | As deep as possible, then back up |
| Data structure | Queue (first in, first out) | Stack (last in, first out) |
| Order from A | A B C D E F | A C F B E D |
| Good for | Fewest hops, shortest path | Exploring every possibility |

## Run it

Needs Python 3 only.

```
python bfs_dfs.py
```

Expected output:

```
BFS from A: ['A', 'B', 'C', 'D', 'E', 'F']
DFS from A: ['A', 'C', 'F', 'B', 'E', 'D']
```

## How it works

- The graph is a dictionary: each node maps to a list of its neighbours.
- `visited` stops us from visiting a node twice (and looping forever).
- The only difference between the two functions is `queue.popleft()` (front) versus `stack.pop()` (top).

## Real-world uses

- BFS: "people you may know", map route finding
- DFS: web crawlers, game AI, maze solving
