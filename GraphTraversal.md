# Assignment 02 — BFS and DFS Graph Traversal

---

## Algorithm (Pseudocode)

### BFS — Breadth First Search

```
BEGIN BFS

  INPUT:
    graph  ← adjacency list
    start  ← starting node

  STEP 1: Initialize visited ← [ ]
  STEP 2: Initialize queue   ← [ start ]

  STEP 3: WHILE queue is NOT empty DO

            STEP 3a: node ← remove first element from queue

            STEP 3b: IF node NOT IN visited THEN
                        Add node to visited
                        FOR each neighbour of node DO
                           Add neighbour to end of queue
                        END FOR
                     END IF

          END WHILE

  STEP 4: RETURN visited

END
```

### DFS — Depth First Search

```
BEGIN DFS (graph, start, visited = [ ])

  STEP 1: Add start to visited

  STEP 2: FOR each neighbour of start DO
              IF neighbour NOT IN visited THEN
                 CALL DFS (graph, neighbour, visited)
              END IF
          END FOR

  STEP 3: RETURN visited

END
```

---



## Problem Statement

Implement **Breadth-First Search (BFS)** and **Depth-First Search (DFS)** to traverse an undirected/directed graph and print the order in which nodes are visited starting from a given node.

---

## Concepts Used

- **Graph**: A set of nodes connected by edges, represented as an adjacency list.
- **BFS**: Explores all neighbours at the current depth before going deeper — uses a **queue**.
- **DFS**: Explores as far as possible along each branch before backtracking — uses **recursion** (implicit stack).

---

## Algorithm — BFS

```
INPUT: graph (adjacency list), start node

1. Initialize visited = []
2. Initialize queue = [start]
3. WHILE queue is not empty:
   a. node = dequeue from front of queue
   b. IF node not in visited:
         Add node to visited
         Enqueue all neighbours of node
4. RETURN visited
```

## Algorithm — DFS

```
INPUT: graph (adjacency list), start node, visited = []

1. Add start to visited
2. FOR each neighbour of start:
   a. IF neighbour not in visited:
         Recursively call DFS(graph, neighbour, visited)
3. RETURN visited
```

---

## Logic Explanation

| Property         | BFS                            | DFS                            |
|------------------|--------------------------------|--------------------------------|
| Data structure   | Queue (FIFO)                   | Call stack (recursion)         |
| Traversal order  | Level by level (breadth-first) | Branch by branch (depth-first) |
| Finds shortest path? | Yes (unweighted graphs)   | Not guaranteed                 |
| Memory usage     | Higher (stores whole frontier) | Lower (stores one path)        |

### BFS Step-by-step (example graph A→B,C; B→D,E; C→F):
```
Queue: [A]
Visit A → Queue: [B, C]
Visit B → Queue: [C, D, E]
Visit C → Queue: [D, E, F]
Visit D → Queue: [E, F]
Visit E → Queue: [F]
Visit F → Queue: []
Result: A → B → C → D → E → F
```

### DFS Step-by-step (same graph):
```
Visit A → go to B → go to D (dead end, backtrack)
         → go to E → go to F (dead end, backtrack all)
         → go to C → F already visited
Result: A → B → D → E → F → C
```

---

## Flowchart — BFS

```
START
  │
  ▼
Input: graph, start node
  │
  ▼
visited=[], queue=[start]
  │
  ▼
Queue empty? ──YES──► RETURN visited
  │NO
  ▼
node = queue.pop(0)
  │
  ▼
node in visited? ──YES──► (loop back)
  │NO
  ▼
Add node to visited
Add neighbours to queue
  │
  └──────────────────► (loop back)
```

---

## Input / Output

**Input (dynamic — entered by user):**
- Graph: node names and their neighbours
- Starting node

**Output:**
- BFS traversal order
- DFS traversal order

**Example:**
```
Graph: A→B,C | B→D,E | C→F | D,E,F→(none)
Start: A

BFS: A -> B -> C -> D -> E -> F
DFS: A -> B -> D -> E -> F -> C
```

---

## Complexity

| Algorithm | Time        | Space       |
|-----------|-------------|-------------|
| BFS       | O(V + E)    | O(V)        |
| DFS       | O(V + E)    | O(V)        |

Where V = number of vertices, E = number of edges.
