"""
README Auto-Generator (Google Gemini version)
------------------------------------------------
Scans a codebase folder, sends the code to Gemini, and generates
a professional README.md file.

Same logic as the OpenAI/Claude versions — only the API call changes.
Gemini's free tier (via Google AI Studio) needs no billing/card, which
makes this the fastest way to get a working demo today.
"""

import os
from pathlib import Path
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()  # reads GOOGLE_API_KEY from a .env file in this folder

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-flash-latest")

# File types we care about — extend this list as needed
CODE_EXTENSIONS = (".py", ".js", ".ts", ".jsx", ".tsx", ".java", ".go")

# Folders to skip so we don't feed junk into the prompt
SKIP_DIRS = {"node_modules", ".git", "venv", ".venv", "__pycache__", "dist", "build"}


def collect_code(folder: str) -> str:
    """Walk the folder and concatenate all relevant source files into one string."""
    code_text = ""
    folder_path = Path(folder)

    for path in folder_path.rglob("*"):
        if any(skip in path.parts for skip in SKIP_DIRS):
            continue
        if path.is_file() and path.suffix in CODE_EXTENSIONS:
            try:
                content = path.read_text(encoding="utf-8", errors="ignore")
                relative = path.relative_to(folder_path)
                code_text += f"\n\n--- FILE: {relative} ---\n{content}"
            except Exception as e:
                print(f"Skipping {path}: {e}")

    return code_text


def generate_readme(folder: str) -> str:
    code = collect_code(folder)

    if not code.strip():
        return "No recognizable code files found in that folder."

    # Context windows are limited, so we truncate large codebases.
    # In class, this is a great moment to explain "context window" to students.
    MAX_CHARS = 12000
    truncated = code[:MAX_CHARS]

    prompt = f"""You are a senior software engineer writing documentation.
Analyze the following codebase and write a clear, professional README.md.

Include these sections:
- Project Title
- Description (1-2 paragraphs, inferred from the code)
- Features (bullet list)
- Tech Stack
- Installation
- Usage
- Project Structure

Be concise and factual. Do not invent features that aren't in the code.

CODEBASE:
{truncated}
"""

    response = model.generate_content(prompt)
    return response.text


if __name__ == "__main__":
    folder = input("Enter path to the project folder you want documented: ").strip()
    readme_content = generate_readme(folder)

    output_path = "README_generated.md"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(readme_content)

    print(f"\n✅ Done! Generated {output_path}\n")
    print("---- Preview ----")
    print(readme_content[:500], "...\n")
