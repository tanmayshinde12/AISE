# AI-Based Unit Test Case Generator and Bug Detector

import os
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_unit_tests(code):
    prompt = f"""
    You are a software testing expert.

    Analyze the following Python code and generate
    unit test cases using Python's unittest framework.

    Requirements:
    1. Test normal input cases.
    2. Test boundary conditions.
    3. Test invalid inputs where applicable.
    4. Include assertions for expected results.
    5. Provide complete, executable test code.

    Python Source Code:
    {code}
    """

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return response.output_text


def detect_bugs(code):
    prompt = f"""
    You are a Python code analysis expert.

    Analyze the following Python program and identify
    potential bugs.

    Check for:
    1. Syntax errors
    2. Logical errors
    3. Runtime errors
    4. Boundary condition issues
    5. Potential security problems

    For each issue, explain the problem and suggest
    a possible correction.

    Python Source Code:
    {code}
    """

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return response.output_text


def main():
    print("=" * 55)
    print(" AI UNIT TEST GENERATOR AND BUG DETECTOR")
    print("=" * 55)

    print("\n1. Generate Unit Test Cases")
    print("2. Detect Bugs in Python Code")

    choice = input("\nEnter your choice (1-2): ").strip()

    print("\nEnter Python source code.")
    print("Type END on a new line to finish:")

    lines = []

    while True:
        line = input()

        if line.strip() == "END":
            break

        lines.append(line)

    code = "\n".join(lines)

    if not code.strip():
        print("Source code cannot be empty.")
        return

    try:
        if choice == "1":
            print("\nGenerating unit test cases...")
            result = generate_unit_tests(code)

            print("\nGenerated Unit Test Cases:\n")
            print(result)

        elif choice == "2":
            print("\nAnalyzing Python code for bugs...")
            result = detect_bugs(code)

            print("\nBug Detection Report:\n")
            print(result)

        else:
            print("Invalid choice. Please select 1 or 2.")

    except Exception as error:
        print("\nError:", error)


if __name__ == "__main__":
    main()