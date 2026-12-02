# Assignment 05 — Hill Climbing Algorithm for N-Queens Problem

---

## Algorithm (Pseudocode)

```
BEGIN NQueens_HillClimbing

  INPUT:
    N  ← board size (number of queens)

  FUNCTION calculate_conflicts (state):
    conflicts ← 0
    FOR i ← 0 TO N-1 DO
      FOR j ← i+1 TO N-1 DO
        IF state[i] == state[j] THEN
           conflicts ← conflicts + 1   ← same row
        END IF
        IF | state[i] - state[j] | == | i - j | THEN
           conflicts ← conflicts + 1   ← same diagonal
        END IF
      END FOR
    END FOR
    RETURN conflicts
  END FUNCTION

  REPEAT  ← random restart loop

    STEP 1: Generate random initial state:
            state ← [ random row for each column in 0..N-1 ]

    REPEAT  ← hill climbing loop

      STEP 2: current_conflicts ← calculate_conflicts (state)

      STEP 3: IF current_conflicts == 0 THEN
                 PRINT solution and chessboard
                 STOP
              END IF

      STEP 4: best_state     ← state
              best_conflicts ← current_conflicts

      STEP 5: FOR each column col in 0..N-1 DO
                FOR each row in 0..N-1 DO
                  IF row == state[col] THEN
                     SKIP   ← same position, no change
                  END IF
                  neighbour        ← copy of state
                  neighbour[col]   ← row
                  IF calculate_conflicts(neighbour) < best_conflicts THEN
                     best_conflicts ← calculate_conflicts(neighbour)
                     best_state     ← neighbour
                  END IF
                END FOR
              END FOR

      STEP 6: IF best_conflicts >= current_conflicts THEN
                 BREAK   ← stuck at local minimum, restart
              END IF

      STEP 7: state ← best_state

    END REPEAT

  END REPEAT

END
```

---



## Problem Statement

Solve the **N-Queens problem** using the **Hill Climbing** algorithm. Place N queens on an N×N chessboard such that no two queens threaten each other — no two queens share the same row, column, or diagonal.

---

## Concepts Used

- **N-Queens Problem**: A classic constraint satisfaction problem. For N=8, place 8 queens on an 8×8 board with zero conflicts.
- **State Representation**: A list of N integers where `state[col]` = row position of the queen in column `col`.
- **Conflicts**: Number of pairs of queens attacking each other (same row or same diagonal).
- **Hill Climbing**: A local search algorithm that iteratively moves to the best neighbouring state. Restarts randomly if stuck at a local minimum.

---

## Algorithm

```
INPUT: N (board size, default 8)

1. REPEAT (random restart loop):
   a. Generate a random initial state:
      state = [random row for each column]

   b. REPEAT (hill climbing loop):
      i.  Calculate current_conflicts = conflicts(state)
      ii. IF current_conflicts == 0: RETURN state (solved)

      iii. best_state = state, best_conflicts = current_conflicts

      iv.  FOR each column col in [0..N-1]:
              FOR each row in [0..N-1]:
                 IF row == state[col]: SKIP
                 Create neighbour by moving queen in col to row
                 IF conflicts(neighbour) < best_conflicts:
                    best_conflicts = conflicts(neighbour)
                    best_state = neighbour

      v.   IF best_conflicts >= current_conflicts:
              BREAK (stuck at local minimum → restart)

      vi.  state = best_state

2. PRINT solution, chessboard
```

---

## Conflict Calculation

```
calculate_conflicts(state):
   conflicts = 0
   FOR i in [0..N-1]:
      FOR j in [i+1..N-1]:
         IF state[i] == state[j]:       → same row → conflict
         IF |state[i]-state[j]| == |i-j|: → same diagonal → conflict
   RETURN conflicts
```

---

## Logic Explanation

The key idea is **steepest ascent hill climbing** — at every step, all N×(N-1) possible single-queen moves are evaluated, and the one that most reduces conflicts is chosen. If no move reduces conflicts (local minimum or plateau), the algorithm **restarts** from a new random configuration.

This restart strategy makes it a **random restart hill climbing** variant, which is highly effective for the N-Queens problem.

### Example (N=4, one possible run):

| Iteration | State       | Conflicts |
|-----------|-------------|-----------|
| Initial   | [2,0,3,1]   | 0 ✓ solved |

(Or if initial has conflicts, it iterates until 0 conflicts or restarts.)

---

## Chessboard Representation

```
State: [1, 3, 0, 2]  (queen in col 0 is at row 1, col 1 at row 3, etc.)

. Q . .
. . . Q
Q . . .
. . Q .
```

`Q` = queen, `.` = empty cell

---

## Flowchart

```
START
  │
  ▼
Input: N (board size)
  │
  ▼
Generate random state
  │
  ▼
Conflicts == 0? ──YES──► PRINT solution & board → STOP
  │NO
  ▼
Evaluate all neighbours
  │
  ▼
Best neighbour better? ──NO──► Restart (new random state)
  │YES
  ▼
Move to best neighbour
  │
  └──────────────────────────► (loop back to conflict check)
```

---

## Input / Output

**Input (dynamic — entered by user):**
- N: number of queens (and board size)

**Output:**
- State array showing each queen's row per column
- Number of conflicts (always 0 for a valid solution)
- Visual chessboard with Q and . characters

**Example (N=8):**
```
Enter the number of queens (N): 8

8-Queens Solution:
State: [3, 6, 2, 7, 1, 4, 0, 5]

Number of Conflicts: 0

Chessboard:
. . . . . . Q .
. . . . Q . . .
. . Q . . . . .
Q . . . . . . .
. . . . . Q . .
. . . . . . . Q
. Q . . . . . .
. . . Q . . . .
```

---

## Complexity

| Metric        | Value                                      |
|---------------|--------------------------------------------|
| Per iteration | O(N³) — N cols × N rows × conflict check   |
| Restarts      | Expected O(1) restarts for N ≤ 100          |
| Space         | O(N) for state array                        |
