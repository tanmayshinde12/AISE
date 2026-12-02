# Assignment 03 — Uniform Cost Search (UCS)

---

## Algorithm (Pseudocode)

```
BEGIN UniformCostSearch

  INPUT:
    graph  ← weighted adjacency list
    start  ← starting node
    goal   ← goal node

  STEP 1: Initialize priority_queue ← [ (0, start, [start]) ]
  STEP 2: Initialize best_cost      ← { start: 0 }

  STEP 3: WHILE priority_queue is NOT empty DO

            STEP 3a: Pop (cost, node, path) with MINIMUM cost
                     from priority_queue

            STEP 3b: IF cost > best_cost[node] THEN
                        SKIP  ← stale entry, ignore
                     END IF

            STEP 3c: PRINT "Visiting:", node, "| Cost:", cost

            STEP 3d: IF node == goal THEN
                        RETURN (path, cost)
                     END IF

            STEP 3e: FOR each (neighbour, edge_cost) of node DO
                        new_cost ← cost + edge_cost
                        IF new_cost < best_cost[neighbour] THEN
                           best_cost[neighbour] ← new_cost
                           Push (new_cost, neighbour, path + [neighbour])
                               into priority_queue
                        END IF
                     END FOR

          END WHILE

  STEP 4: RETURN (None, ∞)   ← goal not reachable

END
```

---



## Problem Statement

Implement **Uniform Cost Search (UCS)** on a weighted directed graph to find the **least-cost path** from a start node to a goal node.

---

## Concepts Used

- **Weighted Graph**: Each edge has a numerical cost.
- **Priority Queue (Min-Heap)**: Always expands the node with the lowest cumulative cost so far.
- **UCS**: A variant of Dijkstra's algorithm that stops as soon as the goal is reached — guarantees the optimal (minimum cost) path.

---

## Algorithm

```
INPUT: graph (weighted adjacency list), start node, goal node

1. Initialize priority_queue = [(0, start, [start])]
            best_cost = {start: 0}

2. WHILE priority_queue is not empty:
   a. Pop (cost, node, path) with minimum cost
   b. IF cost > best_cost[node]: SKIP (stale entry)
   c. PRINT "Visiting: node | Cost: cost"
   d. IF node == goal: RETURN (path, cost)
   e. FOR each (neighbour, edge_cost) of node:
         new_cost = cost + edge_cost
         IF new_cost < best_cost[neighbour]:
            Update best_cost[neighbour] = new_cost
            Push (new_cost, neighbour, path + [neighbour]) to queue

3. IF goal never reached: RETURN (None, ∞)
```

---

## Logic Explanation

UCS expands nodes in order of their **cumulative path cost** from the start. By always picking the cheapest unexplored node, it is guaranteed to find the optimal path.

The `best_cost` dictionary acts as a visited/cost tracker — if a node is re-encountered with a higher cost than already recorded, it is skipped (this handles cycles and redundant paths).

### Example (graph: A→B:2, A→C:5; B→D:4, B→E:3; E→G:1):

| Step | Visiting | Cost |
|------|----------|------|
| 1    | A        | 0    |
| 2    | B        | 2    |
| 3    | E        | 5    |
| 4    | G        | 6    |

**Least-cost path: A → B → E → G (cost = 6)**

---

## Flowchart

```
START
  │
  ▼
Input: graph, start, goal
  │
  ▼
pq = [(0, start, [start])], best_cost = {start:0}
  │
  ▼
pq empty? ──YES──► "No path found"
  │NO
  ▼
Pop (cost, node, path)
  │
  ▼
cost > best_cost[node]? ──YES──► (loop back)
  │NO
  ▼
node == goal? ──YES──► RETURN path, cost
  │NO
  ▼
For each neighbour:
  new_cost = cost + edge_cost
  IF new_cost < best_cost[neighbour]:
     update best_cost, push to pq
  │
  └──────────────────► (loop back)
```

---

## Input / Output

**Input (dynamic — entered by user):**
- Weighted directed graph (node, neighbour, cost)
- Start node
- Goal node

**Output:**
- Nodes visited in order with their cumulative costs
- Least-cost path
- Total cost

**Example:**
```
Start: A | Goal: G

Visiting: A | Cost: 0
Visiting: B | Cost: 2
Visiting: E | Cost: 5
Visiting: G | Cost: 6

Least-Cost Path: A -> B -> E -> G
Total Cost: 6
```

---

## Complexity

| Metric | Value                     |
|--------|---------------------------|
| Time   | O((V + E) log V)          |
| Space  | O(V) for priority queue   |

Where V = vertices, E = edges. The log V factor comes from heap operations.
