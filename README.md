CLI-based-AI/
│
├── main.py             # CLI entry point, reads function and generates tests
├── validator.py        # Validates input and ensures it contains a function
├── Sanitizer.py        # Sanitizes input to prevent prompt injection
├── output_enforcer.py  # handle the output 
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
├── .gitignore          # Excludes .env and unnecessary files
└── .env                # Stores your OpenRouter API key (not pushed to GitHub)


# CLI-based-AI

A Python CLI tool that automatically generates pytest unit tests for any given Python function using an LLM API (OpenRouter).

## Features

Generates pytest tests for a single function.

Rejects invalid input (non-function code).

Deterministic output (temperature=0).

CLI-based and easy to use.

## Requirements

Python 3.10+

OpenRouter API key

Packages: openai, python-dotenv

## The result based on free API so it could be not totally good sometimes
