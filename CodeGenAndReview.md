# Assignment 08 — AI-Based Source Code Generator and Code Reviewer

---

## Algorithm (Pseudocode)

```
BEGIN CodeGenAndReview

  STEP 1: DISPLAY menu:
            1 → Generate Source Code
            2 → Review Source Code

  STEP 2: INPUT choice from user

  ════════════════════════════════════════
  MODE 1: Generate Source Code
  ════════════════════════════════════════

  IF choice == 1 THEN

    STEP 3: INPUT language     ← programming language from user
    STEP 4: INPUT task         ← task description from user

    STEP 5: Construct generation prompt:
              "Generate source code for the following task.
               Programming Language: {language}
               Task Description: {task}
               Requirements:
                 - Write clear and readable code.
                 - Follow standard coding conventions.
                 - Include comments where necessary.
                 - Provide only the source code."

    STEP 6: CALL OpenAI API with prompt
    STEP 7: PRINT generated source code

  END IF

  ════════════════════════════════════════
  MODE 2: Review Source Code
  ════════════════════════════════════════

  IF choice == 2 THEN

    STEP 3: INPUT language  ← programming language from user

    STEP 4: INPUT source code line by line
            REPEAT:
              Read one line
              IF line == "END" THEN STOP input
            END REPEAT
            code ← all lines joined

    STEP 5: Construct review prompt:
              "Review the following {language} source code.
               Analyze for:
                 1. Syntax and logical errors
                 2. Potential bugs
                 3. Security issues
                 4. Performance improvements
                 5. Code readability and best practices
               Source Code:
               {code}"

    STEP 6: CALL OpenAI API with prompt
    STEP 7: PRINT code review report

  END IF

  STEP 8: IF API call FAILED THEN
             PRINT error message
          END IF

  STEP 9: STOP

END
```

---



## Problem Statement

Build a two-mode AI tool that uses the **OpenAI GPT API** to either:
1. **Generate source code** from a task description in any programming language, or
2. **Review existing source code** and produce a detailed analysis report.

---

## Concepts Used

- **Code Generation**: AI produces source code from a natural-language requirement.
- **Code Review**: AI analyzes code for bugs, security issues, performance, and style.
- **Prompt Engineering**: Specific, structured prompts direct the model toward producing actionable output.
- **Multi-line Input**: The code review mode reads multi-line code from the terminal until an `END` sentinel is entered.

---

## Algorithm

```
INPUT: User chooses mode (1=Generate, 2=Review)

─── MODE 1: Generate Code ───────────────────────────────────
1. User enters programming language
2. User enters task description
3. Build prompt:
   "Generate source code for:
    Language: {language}
    Task: {task}
    Requirements: readable, follow conventions, include comments"
4. Call OpenAI API
5. Print generated code

─── MODE 2: Review Code ─────────────────────────────────────
1. User enters programming language
2. User enters source code (line by line, END to finish)
3. Build prompt:
   "Review this {language} code for:
    1. Syntax/logical errors
    2. Potential bugs
    3. Security issues
    4. Performance improvements
    5. Readability and best practices"
4. Call OpenAI API
5. Print code review report
```

---

## Logic Explanation

Both modes follow the same **prompt → API → output** pipeline. The difference is in the prompt template:

### Code Generation Prompt Structure
```
Generate source code for the following task.
Programming Language: {language}
Task Description: {task}
Requirements:
  - Write clear and readable code.
  - Follow standard coding conventions.
  - Include comments where necessary.
  - Provide only the source code.
```

### Code Review Prompt Structure
```
Review the following {language} source code.
Analyze for:
1. Syntax and logical errors
2. Potential bugs
3. Security issues
4. Performance improvements
5. Code readability and best practices
Source Code:
{code}
```

### Multi-line Code Input
```
User types code line by line
When user types "END" on a new line → input stops
All lines joined with newline → passed to API
```

---

## Flowchart

```
START
  │
  ▼
Display: 1=Generate Code, 2=Review Code
  │
  ▼
User enters choice
  │
  ├──(1)─────────────────────────────────────────┐
  │  Enter language + task description            │
  │  Build generation prompt                      │
  │  Call OpenAI API                              │
  │  Print generated code                         │
  │                                               │
  ├──(2)─────────────────────────────────────────┤
  │  Enter language                               │
  │  Enter code (multi-line, END to stop)         │
  │  Build review prompt                          │
  │  Call OpenAI API                              │
  │  Print code review report                     │
  │                                               │
  └──(other)── "Invalid choice" ─────────────────┘
  │
  ▼
STOP
```

---

## Input / Output

**Input (dynamic — entered by user):**
- Mode: `1` or `2`
- Programming language (e.g., Python, Java, C++)
- Task description (mode 1) or source code (mode 2)

**Output:**
- Mode 1: Complete, commented source code in specified language
- Mode 2: Structured code review report with findings and suggestions

**Example — Mode 1:**
```
Enter your choice: 1
Enter programming language: Python
Describe the coding task: Fibonacci sequence using recursion

[AI generates Python Fibonacci code with comments]
```

**Example — Mode 2:**
```
Enter your choice: 2
Enter programming language: Python
Enter source code (type END to finish):
def fib(n):
    return fib(n-1) + fib(n-2)
END

[AI reviews: missing base case, infinite recursion bug, etc.]
```

---

## Dependencies

| Library  | Purpose                        |
|----------|--------------------------------|
| `openai` | OpenAI Python SDK              |
| `os`     | Read `OPENAI_API_KEY` from env |

**Setup:**
```bash
pip install openai
set OPENAI_API_KEY=your_api_key_here
```

---

## Notes

- Input validation ensures neither language nor code/task is submitted empty.
- Error handling catches API failures and prints a descriptive message.
- Model: `gpt-4.1-mini` — fast and cost-effective for code tasks.
