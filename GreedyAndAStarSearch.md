# Assignment 04 — Greedy Best-First Search and A* Search

---

## Algorithm (Pseudocode)

### Greedy Best-First Search

```
BEGIN GreedyBestFirstSearch

  INPUT:
    graph      ← weighted adjacency list
    heuristic  ← h(n) value for each node
    start      ← starting node
    goal       ← goal node

  STEP 1: Initialize priority_queue ← [ (h(start), start, [start]) ]
  STEP 2: Initialize visited        ← { }

  STEP 3: WHILE priority_queue is NOT empty DO

            STEP 3a: Pop (h, node, path) with SMALLEST h
                     from priority_queue

            STEP 3b: IF node IN visited THEN
                        SKIP
                     END IF

            STEP 3c: Mark node as visited

            STEP 3d: IF node == goal THEN
                        RETURN path
                     END IF

            STEP 3e: FOR each (neighbour, cost) of node DO
                        IF neighbour NOT IN visited THEN
                           Push (h(neighbour), neighbour, path + [neighbour])
                               into priority_queue
                        END IF
                     END FOR

          END WHILE

  STEP 4: RETURN None   ← no path found

END
```

### A* Search

```
BEGIN AStarSearch

  INPUT:
    graph      ← weighted adjacency list
    heuristic  ← h(n) value for each node
    start      ← starting node
    goal       ← goal node

  STEP 1: Initialize priority_queue ← [ (h(start), 0, start, [start]) ]
                     where f = h(start), g = 0
  STEP 2: Initialize best_cost      ← { start: 0 }

  STEP 3: WHILE priority_queue is NOT empty DO

            STEP 3a: Pop (f, g, node, path) with SMALLEST f
                     from priority_queue

            STEP 3b: IF g > best_cost[node] THEN
                        SKIP  ← stale entry
                     END IF

            STEP 3c: IF node == goal THEN
                        RETURN (path, g)
                     END IF

            STEP 3d: FOR each (neighbour, edge_cost) of node DO
                        new_g ← g + edge_cost
                        IF new_g < best_cost[neighbour] THEN
                           best_cost[neighbour] ← new_g
                           new_f ← new_g + h(neighbour)
                           Push (new_f, new_g, neighbour, path + [neighbour])
                               into priority_queue
                        END IF
                     END FOR

          END WHILE

  STEP 4: RETURN (None, ∞)   ← no path found

END
```

> **Key difference:** Greedy uses only `h(n)` as priority; A* uses `f(n) = g(n) + h(n)`.
> A* guarantees the optimal path when the heuristic is admissible (never overestimates).

---



## Problem Statement

Implement and compare two informed search algorithms — **Greedy Best-First Search** and **A\* Search** — on a weighted graph. Both algorithms use a **heuristic function** that estimates the remaining cost to the goal.

---

## Concepts Used

- **Heuristic h(n)**: An estimate of the cost from node `n` to the goal.
- **Greedy Best-First Search**: Always expands the node with the smallest `h(n)` — fast but not guaranteed optimal.
- **A\* Search**: Expands based on `f(n) = g(n) + h(n)`, where `g(n)` is the actual cost from start. Guarantees optimal path if heuristic is admissible (never overestimates).

---

## Algorithm — Greedy Best-First Search

```
INPUT: graph, heuristic, start, goal

1. priority_queue = [(h(start), start, [start])]
2. visited = {}

3. WHILE priority_queue is not empty:
   a. Pop (h, node, path) with smallest h
   b. IF node in visited: SKIP
   c. Mark node as visited
   d. IF node == goal: RETURN path
   e. FOR each (neighbour, cost) of node:
         IF neighbour not visited:
            Push (h(neighbour), neighbour, path+[neighbour])

4. RETURN None (no path found)
```

## Algorithm — A* Search

```
INPUT: graph, heuristic, start, goal

1. priority_queue = [(h(start), 0, start, [start])]
   best_cost = {start: 0}

2. WHILE priority_queue is not empty:
   a. Pop (f, g, node, path) with smallest f
   b. IF g > best_cost[node]: SKIP (stale entry)
   c. IF node == goal: RETURN (path, g)
   d. FOR each (neighbour, edge_cost) of node:
         new_g = g + edge_cost
         IF new_g < best_cost[neighbour]:
            best_cost[neighbour] = new_g
            new_f = new_g + h(neighbour)
            Push (new_f, new_g, neighbour, path+[neighbour])

3. RETURN (None, ∞)
```

---

## Logic Explanation

| Property          | Greedy Best-First       | A*                        |
|-------------------|-------------------------|---------------------------|
| Priority key      | h(n) only               | f(n) = g(n) + h(n)        |
| Considers actual cost? | No               | Yes                       |
| Optimal path?     | No (may miss cheaper routes) | Yes (with admissible h) |
| Speed             | Faster (fewer expansions) | Slower but correct       |

### Example (A→B:1, A→C:2; B→G:5, C→G:2; h: A=3, B=1, C=2, G=0):

**Greedy:** Picks B (h=1) over C (h=2) → Path: A → B → G (cost=6, not optimal)

**A\*:**
- A: f = 0+3=3
- B: f = 1+1=2 ← expand
- C: f = 2+2=4
- G via B: f = 1+5+0=6
- G via C: f = 2+2+0=4 ← chosen

**A\* path: A → C → G (cost=4, optimal)**

---

## Flowchart — A*

```
START
  │
  ▼
Input: graph, heuristics, start, goal
  │
  ▼
pq = [(f, 0, start, [start])], best_cost = {start: 0}
  │
  ▼
pq empty? ──YES──► "No path found"
  │NO
  ▼
Pop (f, g, node, path)
  │
  ▼
g > best_cost[node]? ──YES──► (loop back)
  │NO
  ▼
node == goal? ──YES──► RETURN path, g
  │NO
  ▼
For each neighbour:
  new_g = g + edge_cost
  new_f = new_g + h(neighbour)
  IF new_g < best_cost[neighbour]:
     push to pq
  │
  └──────────────────► (loop back)
```

---

## Input / Output

**Input (dynamic — entered by user):**
- Weighted directed graph
- Heuristic value for each node
- Start node and goal node

**Output:**
- Greedy path
- A* path with total cost

**Example:**
```
Start: A | Goal: G

Greedy Best-First Search:
Path: A -> B -> G

A* Search:
Path: A -> C -> G
Total Cost: 4
```

---

## Complexity

| Algorithm          | Time             | Space     |
|--------------------|------------------|-----------|
| Greedy Best-First  | O(b^m)           | O(b^m)    |
| A*                 | O(b^d)           | O(b^d)    |

Where b = branching factor, m = max depth, d = depth of optimal solution.
