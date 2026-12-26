# AgentForge

Building a lightweight AI coding agent from scratch using Python and LLMs.

## Features

AgentForge uses the Google GenAI SDK with function calling to inspect, edit, and run code inside a scoped working directory (`calculator/`):

- **List files and directories** (`get_files_info`)
- **Read file contents** (`get_file_content`, truncated to `MAX_CHARS` from `config.py`)
- **Write or overwrite files** (`write_file`)
- **Execute Python files** (`run_python_file` with optional CLI arguments)

All paths are resolved relative to the configured working directory (`calculator`) to prevent access outside the target directory.

## Project Structure

```text
.
├── main.py                # CLI entry point and Gemini function-calling setup
├── call_function.py       # Function-call dispatcher scoped to calculator/
├── config.py              # Configuration constants (MAX_CHARS)
├── test.py                # Manual test harness for agent tool functions
├── requirements.txt       # Python dependencies
├── .env.example           # Example environment configuration
├── functions/             # Tool implementations and Gemini function schemas
│   ├── get_files_info.py
│   ├── get_file_content.py
│   ├── write_file.py
│   └── run_python_file.py
└── calculator/            # Sample Python project used as the agent's workspace
    ├── main.py
    ├── tests.py
    └── pkg/
        ├── calculator.py
        └── render.py
```

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Create a `.env` file from `.env.example` and add your Gemini API key:
   ```bash
   cp .env.example .env
   ```
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

## Usage

Run the agent with a prompt:

```bash
python main.py "List the files in the project"
```

Pass `--verbose` to display token usage and function-call arguments:

```bash
python main.py "Run tests.py" --verbose
```

Run the tool test script directly:

```bash
python test.py
```
