# Assignment 09 — AI-Based Unit Test Case Generator and Bug Detector

---

## Algorithm (Pseudocode)

```
BEGIN TestGenAndBugDetect

  STEP 1: DISPLAY menu:
            1 → Generate Unit Test Cases
            2 → Detect Bugs in Python Code

  STEP 2: INPUT choice from user

  STEP 3: INPUT Python source code line by line
          REPEAT:
            Read one line
            IF line == "END" THEN STOP input
          END REPEAT
          code ← all lines joined

  STEP 4: IF code is EMPTY THEN
             PRINT "Source code cannot be empty"
             STOP
          END IF

  ════════════════════════════════════════
  MODE 1: Generate Unit Test Cases
  ════════════════════════════════════════

  IF choice == 1 THEN

    STEP 5: Construct test-generation prompt:
              "You are a software testing expert.
               Analyze the following Python code and generate
               unittest test cases.
               Include: normal, boundary, and invalid input cases.
               Provide complete, executable test code.
               Code: {code}"

  END IF

  ════════════════════════════════════════
  MODE 2: Detect Bugs
  ════════════════════════════════════════

  IF choice == 2 THEN

    STEP 5: Construct bug-detection prompt:
              "You are a Python code analysis expert.
               Analyze the following code for:
                 1. Syntax errors
                 2. Logical errors
                 3. Runtime errors
                 4. Boundary condition issues
                 5. Security problems
               For each issue found, explain it and suggest a fix.
               Code: {code}"

  END IF

  STEP 6: CALL OpenAI API with prompt
              model ← gpt-4.1-mini

  STEP 7: IF API call SUCCESSFUL THEN
             PRINT generated result
          ELSE
             PRINT error message
          END IF

  STEP 8: STOP

END
```

---



## Problem Statement

Build an AI-powered tool that uses the **OpenAI GPT API** to either:
1. **Generate unit test cases** for a given Python program using the `unittest` framework, or
2. **Detect bugs** in a Python program and suggest corrections.

---

## Concepts Used

- **Unit Testing**: Testing individual functions/methods in isolation with known inputs and expected outputs.
- **Bug Detection**: Static/logical analysis of code to identify errors, security flaws, and runtime issues.
- **Role-Based Prompting**: The model is told it is a "software testing expert" or "Python code analysis expert" to get domain-specific output.
- **Multi-line Input**: Source code is entered line by line until an `END` sentinel is typed.

---

## Algorithm

```
INPUT: User chooses mode (1=Generate Tests, 2=Detect Bugs)

1. DISPLAY menu:
   1 → Generate Unit Test Cases
   2 → Detect Bugs in Python Code

2. User enters Python source code (multi-line, END to stop)

3. Validate: code must not be empty

─── MODE 1: Generate Unit Tests ────────────────────────────
4a. Build prompt:
    "You are a software testing expert.
     Analyze this Python code and generate unittest test cases.
     Include: normal, boundary, and invalid input cases.
     Provide complete, executable test code.
     Code: {code}"

─── MODE 2: Detect Bugs ─────────────────────────────────────
4b. Build prompt:
    "You are a Python code analysis expert.
     Analyze this code for:
     1. Syntax errors
     2. Logical errors
     3. Runtime errors
     4. Boundary condition issues
     5. Security problems
     For each issue, explain and suggest a correction.
     Code: {code}"

5. CALL OpenAI API with prompt
6. PRINT result
```

---

## Logic Explanation

Both modes share the same **code input pipeline** — only the prompt and output label differ:

| Mode | Prompt Role                | Output                              |
|------|---------------------------|--------------------------------------|
| 1    | Software testing expert   | Complete `unittest` test file        |
| 2    | Python code analysis expert | Bug report with explanations & fixes |

### Unit Test Generation Output Structure (expected from AI)
```python
import unittest

class TestMyFunction(unittest.TestCase):
    def test_normal_case(self):   ...
    def test_boundary_case(self): ...
    def test_invalid_input(self): ...

if __name__ == '__main__':
    unittest.main()
```

### Bug Detection Output Structure (expected from AI)
```
Issue 1: Missing base case in recursive function
  - Type: Runtime error (infinite recursion)
  - Suggestion: Add `if n <= 1: return n`

Issue 2: ...
```

---

## Flowchart

```
START
  │
  ▼
Display: 1=Generate Tests, 2=Detect Bugs
  │
  ▼
User enters choice (1 or 2)
  │
  ▼
User enters Python source code (multi-line, END to stop)
  │
  ▼
Code empty? ──YES──► "Source code cannot be empty" → STOP
  │NO
  ▼
choice == 1?
  ├──YES──► Build test-generation prompt
  │         Call OpenAI API
  │         Print "Generated Unit Test Cases"
  │
  └──NO (2)─► Build bug-detection prompt
              Call OpenAI API
              Print "Bug Detection Report"
  │
  ▼
API error? ──YES──► Print error message
  │
  ▼
STOP
```

---

## Input / Output

**Input (dynamic — entered by user):**
- Mode: `1` or `2`
- Python source code (multi-line terminal input, `END` to finish)

**Output:**
- Mode 1: Complete executable `unittest` test file
- Mode 2: Annotated bug report with explanations and suggested fixes

**Example — Mode 1:**
```
Enter your choice: 1
Enter Python source code (type END to finish):
def add(a, b):
    return a + b
END

Generating unit test cases...

Generated Unit Test Cases:
import unittest
class TestAdd(unittest.TestCase):
    def test_positive(self): self.assertEqual(add(2, 3), 5)
    def test_negative(self): self.assertEqual(add(-1, -1), -2)
    def test_zero(self):     self.assertEqual(add(0, 5), 5)
...
```

---

## Dependencies

| Library  | Purpose                         |
|----------|---------------------------------|
| `openai` | OpenAI Python SDK               |
| `os`     | Read `OPENAI_API_KEY` from env  |

**Setup:**
```bash
pip install openai
set OPENAI_API_KEY=your_api_key_here
```

---

## Notes

- The tool is Python-specific — prompts explicitly target Python's `unittest` framework.
- Empty code submissions are rejected before making the API call.
- Error handling ensures API failures are reported cleanly without crashing.
