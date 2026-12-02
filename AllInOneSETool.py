# AI-Assisted Software Engineering Tool

import os
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def ask_ai(prompt):
    """Send a prompt to the AI API and return the response."""
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )
    return response.output_text


def generate_srs(description):
    """Generate Software Requirement Specification."""
    prompt = f"""
    Generate a structured Software Requirement Specification
    (SRS) for the following software project.

    Include:
    1. Introduction
    2. Project objectives
    3. Functional requirements
    4. Non-functional requirements
    5. System constraints
    6. Expected outcomes

    Project Description:
    {description}
    """
    return ask_ai(prompt)


def generate_code(description, language):
    """Generate source code."""
    prompt = f"""
    Generate clear and readable {language} source code
    for the following requirement.

    Include comments where appropriate.

    Requirement:
    {description}
    """
    return ask_ai(prompt)


def review_code(code):
    """Review source code and identify potential problems."""
    prompt = f"""
    Review the following source code.

    Identify:
    1. Potential bugs
    2. Logical errors
    3. Security concerns
    4. Performance issues
    5. Suggested improvements

    Source Code:
    {code}
    """
    return ask_ai(prompt)


def generate_tests(code):
    """Generate unit test cases."""
    prompt = f"""
    Generate Python unit test cases for the following code
    using the unittest framework.

    Include normal cases, boundary cases, and invalid
    input cases where applicable.

    Source Code:
    {code}
    """
    return ask_ai(prompt)


def main():
    print("=" * 60)
    print(" AI-ASSISTED SOFTWARE ENGINEERING TOOL")
    print("=" * 60)

    print("\n1. Generate SRS Documentation")
    print("2. Generate Source Code")
    print("3. Review Source Code")
    print("4. Generate Unit Test Cases")

    choice = input("\nEnter your choice (1-4): ").strip()

    if choice == "1":
        description = input(
            "\nEnter the software project description: "
        ).strip()

        if not description:
            print("Project description cannot be empty.")
            return

        prompt_function = generate_srs
        arguments = (description,)

    elif choice == "2":
        language = input(
            "\nEnter programming language: "
        ).strip()

        description = input(
            "Describe the coding requirement: "
        ).strip()

        if not language or not description:
            print("Language and requirement are required.")
            return

        prompt_function = generate_code
        arguments = (description, language)

    elif choice in ("3", "4"):
        print("\nEnter source code.")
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

        if choice == "3":
            prompt_function = review_code
        else:
            prompt_function = generate_tests

        arguments = (code,)

    else:
        print("Invalid choice. Please select 1, 2, 3, or 4.")
        return

    print("\nProcessing your request using AI...")

    try:
        result = prompt_function(*arguments)

        print("\n" + "=" * 60)
        print("AI-GENERATED RESULT")
        print("=" * 60)
        print(result)

    except Exception as error:
        print("\nUnable to process the request.")
        print("Error:", error)


if __name__ == "__main__":
    main()