# AI-Based Source Code Generator and Code Reviewer

import os
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_code(task, language):
    prompt = f"""
    Generate source code for the following task.

    Programming Language: {language}
    Task Description: {task}

    Requirements:
    - Write clear and readable code.
    - Follow standard coding conventions.
    - Include comments where necessary.
    - Provide only the source code.
    """

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return response.output_text


def review_code(code, language):
    prompt = f"""
    Review the following source code written in {language}.

    Analyze the code for:
    1. Syntax and logical errors
    2. Potential bugs
    3. Security issues
    4. Performance improvements
    5. Code readability and best practices

    Provide findings and suggested improvements.

    Source Code:
    {code}
    """

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return response.output_text


def main():
    print("=" * 55)
    print(" AI SOURCE CODE GENERATOR AND CODE REVIEWER")
    print("=" * 55)

    print("\n1. Generate Source Code")
    print("2. Review Source Code")

    choice = input("\nEnter your choice (1-2): ").strip()

    if choice == "1":
        language = input(
            "\nEnter programming language: "
        ).strip()

        task = input(
            "Describe the coding task: "
        ).strip()

        if not language or not task:
            print("Language and task description are required.")
            return

        print("\nGenerating source code...")

        try:
            result = generate_code(task, language)
            print("\nGenerated Source Code:\n")
            print(result)

        except Exception as error:
            print("Error generating code:", error)

    elif choice == "2":
        language = input(
            "\nEnter programming language: "
        ).strip()

        print("Enter source code.")
        print("Type END on a new line to finish:")

        lines = []

        while True:
            line = input()

            if line.strip() == "END":
                break

            lines.append(line)

        code = "\n".join(lines)

        if not language or not code.strip():
            print("Language and source code are required.")
            return

        print("\nReviewing source code...")

        try:
            result = review_code(code, language)
            print("\nCode Review Report:\n")
            print(result)

        except Exception as error:
            print("Error reviewing code:", error)

    else:
        print("Invalid choice. Please select 1 or 2.")


if __name__ == "__main__":
    main()