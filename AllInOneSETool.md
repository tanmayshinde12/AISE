# Assignment 10 — AI-Assisted Software Engineering Tool

---

## Algorithm (Pseudocode)

```
BEGIN AllInOneSETool

  STEP 1: DISPLAY menu:
            1 → Generate SRS
            2 → Generate Source Code
            3 → Review Source Code
            4 → Generate Unit Test Cases

  STEP 2: INPUT choice from user

  ════════════════════════════════════════
  MODE 1: Generate SRS
  ════════════════════════════════════════

  IF choice == 1 THEN
    INPUT project_description
    prompt ← generate_srs (project_description)
  END IF

  ════════════════════════════════════════
  MODE 2: Generate Source Code
  ════════════════════════════════════════

  IF choice == 2 THEN
    INPUT language
    INPUT requirement_description
    prompt ← generate_code (requirement_description, language)
  END IF

  ════════════════════════════════════════
  MODE 3: Review Source Code
  ════════════════════════════════════════

  IF choice == 3 THEN
    INPUT source code line by line
    REPEAT:
      Read one line
      IF line == "END" THEN STOP input
    END REPEAT
    code   ← all lines joined
    prompt ← review_code (code)
  END IF

  ════════════════════════════════════════
  MODE 4: Generate Unit Test Cases
  ════════════════════════════════════════

  IF choice == 4 THEN
    INPUT source code line by line
    REPEAT:
      Read one line
      IF line == "END" THEN STOP input
    END REPEAT
    code   ← all lines joined
    prompt ← generate_tests (code)
  END IF

  ════════════════════════════════════════
  CENTRAL AI FUNCTION — ask_ai(prompt)
  ════════════════════════════════════════

  STEP 3: Pass selected prompt to ask_ai (prompt)
              CALL OpenAI API with model gpt-4.1-mini

  STEP 4: IF API call SUCCESSFUL THEN
             result ← response.output_text
             PRINT "AI-GENERATED RESULT:"
             PRINT result
          ELSE
             PRINT "Unable to process request"
             PRINT error message
          END IF

  STEP 5: STOP

END
```

> **Function Dispatch Pattern:** Each menu choice maps to a dedicated
> prompt-building function. All functions pass their result to the
> single central `ask_ai(prompt)` function, keeping the code clean
> and extensible.

---



## Problem Statement

Build a comprehensive **AI-Assisted Software Engineering Tool** that integrates multiple AI-powered capabilities in a single menu-driven program using the **OpenAI GPT API**:
1. **Generate SRS Documentation** from a project description
2. **Generate Source Code** in any programming language
3. **Review Source Code** for bugs, security, and performance
4. **Generate Unit Test Cases** using Python's `unittest` framework

---

## Concepts Used

- **SRS (Software Requirement Specification)**: Structured documentation capturing what a system must do.
- **Code Generation**: AI produces implementation from a natural-language requirement.
- **Code Review**: AI analyzes code for quality, correctness, and security issues.
- **Unit Test Generation**: AI produces test cases covering normal, boundary, and invalid inputs.
- **Function Dispatch Pattern**: User choice maps directly to a function and its arguments, enabling clean, extensible code.

---

## Algorithm

```
INPUT: User selects mode (1–4)

─── MODE 1: Generate SRS ───────────────────────────────────
1. User enters project description
2. Prompt: "Generate a structured SRS including:
            Introduction, Objectives, Functional requirements,
            Non-functional requirements, Constraints, Outcomes
            For: {description}"
3. Call AI → Print SRS

─── MODE 2: Generate Code ──────────────────────────────────
1. User enters programming language + requirement description
2. Prompt: "Generate clear {language} code with comments for:
            {description}"
3. Call AI → Print code

─── MODE 3: Review Code ────────────────────────────────────
1. User enters source code (multi-line, END to stop)
2. Prompt: "Review this code. Identify: bugs, logical errors,
            security concerns, performance issues, improvements.
            Code: {code}"
3. Call AI → Print review report

─── MODE 4: Generate Unit Tests ────────────────────────────
1. User enters source code (multi-line, END to stop)
2. Prompt: "Generate Python unittest cases for this code.
            Cover normal, boundary, and invalid inputs.
            Code: {code}"
3. Call AI → Print test cases

5. All modes call: ask_ai(prompt) → returns response text
```

---

## Logic Explanation

### Central AI Function
```python
def ask_ai(prompt):
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )
    return response.output_text
```
Every mode builds a specialized prompt and passes it to this single function — separation of concerns keeps the code clean.

### Function Dispatch Pattern
```python
# Instead of if/elif chains for the actual AI call:
prompt_function = generate_srs       # or generate_code / review_code / generate_tests
arguments = (description,)           # or (description, language) / (code,)
result = prompt_function(*arguments) # uniform call regardless of mode
```
This makes adding new modes straightforward — define a new function and add it to the menu.

### Prompt Comparison Across Modes

| Mode        | Prompt Focus                              | Key Sections in Prompt             |
|-------------|-------------------------------------------|------------------------------------|
| SRS         | Structured documentation                 | Intro, Objectives, Requirements    |
| Code Gen    | Readable, commented implementation        | Language, Requirement, Style guide |
| Code Review | Analytical, critical quality check       | Bug, Security, Performance, Style  |
| Unit Tests  | Test coverage, executable test code       | Normal, Boundary, Invalid cases    |

---

## Flowchart

```
START
  │
  ▼
Display: 1=SRS, 2=Code Gen, 3=Review, 4=Tests
  │
  ▼
User enters choice
  │
  ├──(1)── Enter project description
  │        → generate_srs(description)
  │
  ├──(2)── Enter language + requirement
  │        → generate_code(description, language)
  │
  ├──(3)── Enter code (multi-line, END to stop)
  │        → review_code(code)
  │
  ├──(4)── Enter code (multi-line, END to stop)
  │        → generate_tests(code)
  │
  └──(other)── "Invalid choice" → STOP
  │
  ▼
prompt_function(*arguments)
  │
  ▼
ask_ai(prompt) → OpenAI API (gpt-4.1-mini)
  │
  ▼
API success? ──NO──► "Unable to process" + error → STOP
  │YES
  ▼
Print "AI-GENERATED RESULT"
Print result
  │
  ▼
STOP
```

---

## Input / Output

**Input (dynamic — entered by user):**
- Mode: `1`, `2`, `3`, or `4`
- Mode-specific: description, language, or multi-line source code

**Output:**
- Formatted AI-generated content based on the selected mode

**Example — Mode 1:**
```
Enter your choice: 1
Enter project description: Online food ordering system

[AI generates full SRS with sections: Introduction, Objectives,
 Functional Requirements, Non-Functional Requirements, Constraints]
```

**Example — Mode 4:**
```
Enter your choice: 4
Enter source code (type END to finish):
def divide(a, b):
    return a / b
END

[AI generates: test_normal, test_zero_division, test_negative cases]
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

## Comparison with Assignment 07, 08, 09

| Feature                   | A07  | A08  | A09  | A10  |
|---------------------------|------|------|------|------|
| SRS Generation            | ✓    | ✗    | ✗    | ✓    |
| User Stories / Docs       | ✓    | ✗    | ✗    | ✗    |
| Code Generation           | ✗    | ✓    | ✗    | ✓    |
| Code Review               | ✗    | ✓    | ✗    | ✓    |
| Unit Test Generation      | ✗    | ✗    | ✓    | ✓    |
| Bug Detection             | ✗    | ✗    | ✓    | ✗    |

Assignment 10 is a **combined, all-in-one** tool that consolidates the most useful features from A07, A08, and A09.
