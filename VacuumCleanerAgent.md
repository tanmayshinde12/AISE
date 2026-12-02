# Assignment 01 — Vacuum Cleaner Agent (Simple Reflex Agent)

---

## Algorithm (Pseudocode)

```
BEGIN VacuumCleanerAgent

  INPUT:
    roomA_state  ← Dirty / Clean
    roomB_state  ← Dirty / Clean
    location     ← A / B

  REPEAT:

    STEP 1: Observe current location and room state.

    STEP 2: IF state[location] == "Dirty" THEN
               Action ← SUCK
               state[location] ← "Clean"
               PRINT "Action: SUCK at Room", location

            ELSE IF location == "A" THEN
               Action ← MOVE RIGHT
               location ← "B"
               PRINT "Action: MOVE RIGHT to Room B"

            ELSE IF location == "B" THEN
               Action ← MOVE LEFT
               location ← "A"
               PRINT "Action: MOVE LEFT to Room A"

    STEP 3: IF state["A"] == "Clean" AND state["B"] == "Clean" THEN
               PRINT "All rooms are clean."
               STOP

  END REPEAT

END
```

---



## Problem Statement

Simulate a two-room vacuum cleaner agent that uses a **Simple Reflex Agent** strategy to clean rooms A and B. The agent reacts purely to its current percept (location + room state) without maintaining any memory of past actions.

---

## Concepts Used

- **Agent**: An entity that perceives its environment and acts on it.
- **Simple Reflex Agent**: Makes decisions based only on the current percept, using condition-action rules.
- **Environment**: Two rooms — A and B — each can be `Dirty` or `Clean`.

---

## Algorithm

```
1. INPUT: Initial state of Room A and Room B (Dirty / Clean)
           Starting location of the agent (A or B)

2. REPEAT:
   a. Observe current location and environment state.
   b. IF current room is Dirty:
         Action → SUCK (clean the room)
   c. ELSE IF location is A:
         Action → MOVE RIGHT (go to B)
   d. ELSE IF location is B:
         Action → MOVE LEFT (go to A)

3. IF both Room A and Room B are Clean:
      PRINT "All rooms are clean."
      STOP
```

---

## Logic Explanation

| Percept (Location, Room State) | Action      |
|-------------------------------|-------------|
| Any room is Dirty             | SUCK        |
| Location = A, A is Clean      | MOVE RIGHT  |
| Location = B, B is Clean      | MOVE LEFT   |

The loop continues until both rooms are confirmed clean. Because each `SUCK` action cleans one room and the agent always moves to the other room after cleaning, it takes at most 2–3 iterations to clean both rooms.

---

## Flowchart

```
START
  │
  ▼
Input: Room A state, Room B state, Start location
  │
  ▼
┌─────────────────────────────────┐
│  Observe current location &     │
│  room state                     │
└──────────────┬──────────────────┘
               │
        Room Dirty?
       /         \
     YES          NO
      │            │
   SUCK         Location = A?
      │          /      \
      │        YES       NO (B)
      │         │         │
      │    MOVE RIGHT  MOVE LEFT
      │         │         │
      └────►────┴─────────┘
               │
        Both Clean?
       /         \
     YES          NO
      │            │
   PRINT         (loop back)
  "All Clean"
      │
    STOP
```

---

## Input / Output

**Input (dynamic — entered by user):**
- State of Room A: `Dirty` or `Clean`
- State of Room B: `Dirty` or `Clean`
- Starting location: `A` or `B`

**Output:**
- Step-by-step actions of the agent
- Final message when all rooms are clean

**Example:**
```
Room A state: Dirty
Room B state: Dirty
Starting location: A

Current Location: A | Environment: {'A': 'Dirty', 'B': 'Dirty'}
Action: SUCK

Current Location: B | Environment: {'A': 'Clean', 'B': 'Dirty'}
Action: SUCK  (after moving)

All rooms are clean.
Task Completed.
```

---

## Complexity

| Metric | Value |
|--------|-------|
| Time   | O(n) where n = number of dirty rooms (max 2) |
| Space  | O(1) — only current state is stored |
