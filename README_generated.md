# README Auto-Generator (Gemini Version)

An automated utility that scans a local codebase directory and generates a professional, structured `README.md` file using Google's Gemini generative AI model. 

The script scans a folder recursively, filters out dependency and build directories, gathers source code files up to a defined limit, and leverages the `gemini-flash-latest` model to draft clean project documentation.

## Features

- **Automated Directory Scanning**: Recursively traverses a target folder to collect code content.
- **Smart Directory Filtering**: Skips bulky or irrelevant directories such as `node_modules`, `.git`, `venv`, `.venv`, `__pycache__`, `dist`, and `build`.
- **Targeted File Extensions**: Only extracts code from specific formats: `.py`, `.js`, `.ts`, `.jsx`, `.tsx`, `.java`, and `.go`.
- **Size Limitation & Truncation**: Restricts the prompt payload to a maximum of 12,000 characters to keep context size predictable and fast.
- **Gemini API Integration**: Uses Google's AI Studio suite (`gemini-flash-latest`) for rapid prompt evaluation.
- **Local Output Generation**: Saves the completed markdown documentation locally as `README_generated.md`.

## Tech Stack

- **Language**: Python 3.x
- **AI Platform**: Google Generative AI SDK (`google-generativeai`)
- **LLM Model**: `gemini-flash-latest`
- **Configuration**: `python-dotenv` for local environment variable management

## Installation

1. Ensure Python 3 is installed on your machine.
2. Install the required dependencies:
   ```bash
   pip install google-generativeai python-dotenv
   ```
3. Create a `.env` file in the same directory as the script:
   ```env
   GOOGLE_API_KEY=your_actual_google_api_key_here
   ```

## Usage

1. Run the generator script:
   ```bash
   python readme_generator_gemini.py
   ```
2. Enter the path to the directory you wish to document when prompted:
   ```text
   Enter path to the project folder you want documented: /path/to/your/codebase
   ```
3. Once completed, the generated markdown will be written to `README_generated.md` in your current working directory, and a brief terminal preview will display.

## Project Structure

```text
.
├── .env                       # Environment configuration (stores API keys)
└── readme_generator_gemini.py  # Main script for scanning codebases and calling Gemini
```