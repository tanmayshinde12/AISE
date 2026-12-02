# Assignment 06 — CSP using Backtracking: Map Coloring

## Problem Statement

Solve the **Map Coloring Problem** using **Constraint Satisfaction Problem (CSP)** with **Backtracking**. Color regions of a map such that no two adjacent regions share the same color.

---

## Concepts Used

- **CSP (Constraint Satisfaction Problem)**: A problem defined by variables, domains, and constraints.
  - **Variables**: Regions of the map
  - **Domain**: Available colors (e.g., Red, Green, Blue)
  - **Constraint**: Adjacent regions must have different colors
- **Backtracking**: A systematic search that tries each value for a variable, checks constraints, and backtracks if a conflict is found.

---

## Algorithm

```
INPUT: graph (map as adjacency list), colors (available colors)

1. color_assignment = {}  (empty)

2. FUNCTION backtracking(regions):
   a. IF all regions are colored: RETURN True (solution found)

   b. Select the next uncolored region

   c. FOR each color in colors:
      i.  IF is_safe(region, color):
             Assign color to region
             IF backtracking(regions) == True: RETURN True
             ELSE: Remove color (BACKTRACK)

   d. RETURN False (no color worked → trigger backtrack)

3. FUNCTION is_safe(region, color):
   FOR each neighbour of region:
      IF neighbour already has this color: RETURN False
   RETURN True

4. CALL backtracking(regions)
5. PRINT color_assignment
```

---

## Logic Explanation

Backtracking explores the search space as a tree:
- Each level = one region being colored
- Each branch = one color choice
- Pruning happens when `is_safe()` returns False — no need to explore that branch further

### Example (4 regions: A-B-C-D, triangle + D adjacent to B and C):

```
Assign A = Red
  Assign B = Green (B adj A: Red ✓)
    Assign C = Blue (C adj A:Red, B:Green ✓)
      Assign D = Red (D adj B:Green, C:Blue ✓) ← Solution found!
```

If a dead-end is hit:
```
Assign A = Red
  Assign B = Red ← CONFLICT (B adj A, both Red) → try next color
  Assign B = Green ← OK, continue...
```

---

## Flowchart

```
START
  │
  ▼
Input: graph (adjacency list), colors
  │
  ▼
color_assignment = {}
  │
  ▼
backtracking(regions)
  │
  ▼
All regions colored? ──YES──► PRINT solution → STOP
  │NO
  ▼
Pick next uncolored region
  │
  ▼
Try next color
  │
  ▼
is_safe(region, color)? ──NO──► Try next color (or backtrack if none left)
  │YES
  ▼
Assign color
  │
  ▼
Recurse: backtracking(regions)
  │
Returned False? ──YES──► Remove color (backtrack) → Try next color
  │NO
  ▼
RETURN True
```

---

## Input / Output

**Input (dynamic — entered by user):**
- Map graph: region names and their adjacent regions
- Available colors (default: Red, Green, Blue)

**Output:**
- Color assigned to each region
- Confirmation that all constraints are satisfied

**Example:**
```
Regions: A, B, C, D
Adjacency: A-B, A-C, B-C, B-D, C-D
Colors: Red, Green, Blue

Map Coloring Solution:
A : Red
B : Green
C : Blue
D : Red

All constraints satisfied.
```

---

## Why 3 Colors?

By the **Four Color Theorem**, any planar map can be colored with at most 4 colors. Most simple maps need only 3. If the graph is not 3-colorable, the algorithm returns "No solution exists."

---

## Complexity

| Metric | Value                                   |
|--------|-----------------------------------------|
| Time   | O(d^n) worst case (d=colors, n=regions) |
| Space  | O(n) for the recursion stack            |

Backtracking with constraint checking prunes the search space significantly in practice.
