# AISE — AI in Software Engineering Assignments

This repository contains 10 Python assignments covering core AI and software engineering concepts, from classical search algorithms to GPT-powered developer tools.

Each assignment has:
- A Python implementation (e.g. `VacuumCleanerAgent.py`) with dynamic terminal input
- A detailed algorithm and logic document (e.g. `VacuumCleanerAgent.md`)

---

## Quick Reference

| # | Topic | Key Concept | External API |
|---|-------|-------------|:---:|
| 01 | Vacuum Cleaner Agent | Simple Reflex Agent | — |
| 02 | Graph Traversal | BFS, DFS | — |
| 03 | Uniform Cost Search | Priority Queue, Optimal Path | — |
| 04 | Greedy & A* Search | Heuristics, f(n)=g(n)+h(n) | — |
| 05 | N-Queens | Hill Climbing, Local Search | — |
| 06 | Map Coloring | CSP, Backtracking | — |
| 07 | Docs Generator | Prompt Engineering, LLM | OpenAI |
| 08 | Code Gen & Review | Code Analysis, LLM | OpenAI |
| 09 | Test Gen & Bug Detect | Unit Testing, Static Analysis | OpenAI |
| 10 | All-in-One SE Tool | Function Dispatch, LLM | OpenAI |

## Assignments

### Assignment 01 — Vacuum Cleaner Agent
**File:** `VacuumCleanerAgent.py` | **Docs:** `VacuumCleanerAgent.md`

Simulates a two-room vacuum cleaner using a **Simple Reflex Agent**. The agent observes its current location and room state, then decides to either suck (clean) or move to the other room. Repeats until both rooms are clean.

---

### Assignment 02 — BFS and DFS Graph Traversal
**File:** `GraphTraversal.py` | **Docs:** `GraphTraversal.md`

Implements **Breadth-First Search (BFS)** and **Depth-First Search (DFS)** on a user-defined graph. BFS uses a queue to explore level by level; DFS uses recursion to explore depth first. Both print the order of visited nodes.

---

### Assignment 03 — Uniform Cost Search (UCS)
**File:** `UniformCostSearch.py` | **Docs:** `UniformCostSearch.md`

Finds the **least-cost path** between two nodes in a weighted directed graph using a priority queue (min-heap). Guarantees the optimal path by always expanding the lowest-cost frontier node first.

---

### Assignment 04 — Greedy Best-First Search and A* Search
**File:** `GreedyAndAStarSearch.py` | **Docs:** `GreedyAndAStarSearch.md`

Implements two informed search algorithms on a weighted graph with heuristics. **Greedy Best-First Search** expands based on heuristic estimate only (fast, not always optimal). **A\* Search** combines actual cost and heuristic — guarantees the optimal path with an admissible heuristic.

---

### Assignment 05 — Hill Climbing for N-Queens Problem
**File:** `NQueens.py` | **Docs:** `NQueens.md`

Solves the **N-Queens problem** using **random-restart hill climbing**. Starts with a random board, iteratively moves to the best neighbouring state (fewest queen conflicts), and restarts if stuck at a local minimum. Prints the solution board with Q and . characters.

---

### Assignment 06 — CSP Map Coloring with Backtracking
**File:** `MapColoring.py` | **Docs:** `MapColoring.md`

Solves the **Map Coloring Problem** as a Constraint Satisfaction Problem (CSP) using **backtracking**. Colors regions of a user-defined map so no two adjacent regions share the same color. Backtracks when a conflict is found and tries the next available color.

---

### Assignment 07 — AI Software Documentation Generator
**File:** `DocsGenerator.py` | **Docs:** `DocsGenerator.md`

Uses the **OpenAI GPT API** to generate professional software documents from a plain-text project description. Supports three document types: **SRS (Software Requirement Specification)**, **User Stories**, and **Software Documentation**.

---

### Assignment 08 — AI Source Code Generator and Reviewer
**File:** `CodeGenAndReview.py` | **Docs:** `CodeGenAndReview.md`

A two-mode GPT-powered tool. **Mode 1** generates source code in any programming language from a task description. **Mode 2** accepts existing code and produces a detailed review covering bugs, security issues, performance, and style.

---

### Assignment 09 — AI Unit Test Generator and Bug Detector
**File:** `TestGenAndBugDetect.py` | **Docs:** `TestGenAndBugDetect.md`

Uses the **OpenAI GPT API** to analyze Python source code. **Mode 1** generates complete, executable `unittest` test cases covering normal, boundary, and invalid inputs. **Mode 2** detects bugs, logical errors, and security problems with suggested fixes.

---

### Assignment 10 — AI-Assisted Software Engineering Tool
**File:** `AllInOneSETool.py` | **Docs:** `AllInOneSETool.md`

A combined, all-in-one AI tool that integrates four capabilities in a single menu: **SRS generation**, **source code generation**, **code review**, and **unit test generation**. Uses a function-dispatch pattern so each mode maps cleanly to a dedicated prompt-building function.

---

## Setup

Assignments 07–10 require an OpenAI API key:

```bash
pip install openai
```

```powershell
# PowerShell
$env:OPENAI_API_KEY = "your_api_key_here"
```

Assignments 01–06 have no external dependencies — they run with standard Python 3.

---

