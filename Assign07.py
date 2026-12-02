# AI-Based SRS and Software Documentation Generator

import os
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_documentation(project_description, document_type):
    prompt = f"""
    You are a professional software engineer.

    Generate {document_type} for the following software project:

    Project Description:
    {project_description}

    Make the output clear, structured, professional,
    and suitable for software engineering documentation.
    """

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return response.output_text


def main():
    print("=" * 55)
    print(" AI SOFTWARE DOCUMENTATION GENERATOR")
    print("=" * 55)

    print("\nSelect Document Type:")
    print("1. Software Requirement Specification (SRS)")
    print("2. User Stories")
    print("3. Software Documentation")

    choice = input("\nEnter your choice (1-3): ")

    document_types = {
        "1": "Software Requirement Specification (SRS)",
        "2": "User Stories",
        "3": "Software Documentation"
    }

    if choice not in document_types:
        print("Invalid choice. Please select 1, 2, or 3.")
        return

    project_description = input(
        "\nEnter the software project description: "
    ).strip()

    if not project_description:
        print("Project description cannot be empty.")
        return

    print("\nGenerating documentation using AI...")

    try:
        result = generate_documentation(
            project_description,
            document_types[choice]
        )

        print("\n" + "=" * 55)
        print("GENERATED DOCUMENTATION")
        print("=" * 55)
        print(result)

    except Exception as error:
        print("\nError generating documentation:", error)


if __name__ == "__main__":
    main()