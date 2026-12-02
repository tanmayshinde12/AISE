# Assignment 07 — AI-Based SRS and Software Documentation Generator

---

## Algorithm (Pseudocode)

```
BEGIN DocsGenerator

  STEP 1: DISPLAY menu:
            1 → SRS (Software Requirement Specification)
            2 → User Stories
            3 → Software Documentation

  STEP 2: INPUT choice from user

  STEP 3: IF choice NOT IN [1, 2, 3] THEN
             PRINT "Invalid choice"
             STOP
          END IF

  STEP 4: INPUT project_description from user

  STEP 5: IF project_description is EMPTY THEN
             PRINT "Description cannot be empty"
             STOP
          END IF

  STEP 6: Construct prompt:
            "You are a professional software engineer.
             Generate {document_type} for the following project:
             {project_description}
             Make it clear, structured, and professional."

  STEP 7: CALL OpenAI API with prompt
              model ← gpt-4.1-mini

  STEP 8: IF API call SUCCESSFUL THEN
             PRINT generated documentation
          ELSE
             PRINT error message
          END IF

  STEP 9: STOP

END
```

> **Document type mapping:**
> Choice 1 → SRS | Choice 2 → User Stories | Choice 3 → Software Documentation

---



## Problem Statement

Build an AI-powered tool that uses the **OpenAI GPT API** to automatically generate professional software engineering documents from a natural-language project description. Supported document types are **SRS (Software Requirement Specification)**, **User Stories**, and **Software Documentation**.

---

## Concepts Used

- **Large Language Model (LLM)**: GPT-4.1-mini is used as the AI backend.
- **Prompt Engineering**: Structured prompts guide the model to produce formatted, role-specific documentation.
- **OpenAI API**: The `client.responses.create()` method sends a prompt and returns generated text.
- **Role-Based Prompting**: The model is told it is a "professional software engineer" to improve output quality.

---

## Algorithm

```
INPUT: Document type choice (1/2/3), Project description (text)

1. DISPLAY menu:
   1 → SRS
   2 → User Stories
   3 → Software Documentation

2. User selects document_type

3. User enters project_description

4. Build prompt:
   "You are a professional software engineer.
    Generate {document_type} for:
    {project_description}
    Make it clear, structured, and professional."

5. CALL OpenAI API with prompt

6. PRINT generated documentation

7. Handle any API errors gracefully
```

---

## Logic Explanation

The core logic is **prompt construction**. The quality of AI output depends entirely on how the prompt is structured:

| Component          | Purpose                                           |
|--------------------|---------------------------------------------------|
| Role assignment    | "You are a professional software engineer"        |
| Task specification | "Generate {document_type}"                        |
| Input data         | Project description provided by user              |
| Quality guidelines | "clear, structured, professional, suitable for SE"|

### Document Type Mapping

| Choice | Document Type                              |
|--------|--------------------------------------------|
| 1      | Software Requirement Specification (SRS)   |
| 2      | User Stories                               |
| 3      | Software Documentation                     |

---

## Flowchart

```
START
  │
  ▼
Display menu (1=SRS, 2=User Stories, 3=Docs)
  │
  ▼
User enters choice
  │
  ▼
Valid choice? ──NO──► "Invalid choice" → STOP
  │YES
  ▼
User enters project description
  │
  ▼
Description empty? ──YES──► "Cannot be empty" → STOP
  │NO
  ▼
Build structured prompt with role + task + description
  │
  ▼
Call OpenAI API (gpt-4.1-mini)
  │
  ▼
API success? ──NO──► Print error message → STOP
  │YES
  ▼
Print generated documentation
  │
  ▼
STOP
```

---

## Input / Output

**Input (dynamic — entered by user):**
- Document type: `1`, `2`, or `3`
- Project description: free-form natural language text

**Output:**
- Fully generated, structured document from AI

**Example:**
```
Select Document Type:
1. Software Requirement Specification (SRS)
2. User Stories
3. Software Documentation

Enter your choice: 1
Enter project description: A mobile app for tracking daily water intake

Generating documentation...

[AI-generated SRS with Introduction, Objectives, Functional Requirements, etc.]
```

---

## Dependencies

| Library  | Purpose                        |
|----------|--------------------------------|
| `openai` | OpenAI Python SDK for API calls|
| `os`     | Read `OPENAI_API_KEY` from env |

**Setup:**
```bash
pip install openai
set OPENAI_API_KEY=your_api_key_here
```

---

## Notes

- The OpenAI API key must be set as an environment variable `OPENAI_API_KEY`.
- Model used: `gpt-4.1-mini` — cost-efficient, capable of generating structured documents.
- Output quality improves with a detailed, specific project description.
