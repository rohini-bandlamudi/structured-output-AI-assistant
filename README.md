
# Structured Output AI Assistant

## Project Overview

The Structured Output AI Assistant is a Python-based Student Service Desk application. It identifies student queries, classifies them into predefined categories and generates structured JSON responses.

## Objectives

- Classify student messages.
- Identify student service requests.
- Generate structured JSON responses.
- Validate JSON output.
- Handle invalid and unsupported messages.

## Permitted Categories

1. Academic
2. Administrative
3. Technical
4. Laboratory

## Technologies Used

- Python
- JSON
- JSON Schema
- VS Code

## Project Structure

```text
Structured_Output_AI_Assistant/
│
├── main.py
├── prompts.py
├── test_dataset.json
├── test_program.py
├── heldout_dataset.json
├── evaluation.py
├── evaluation_report.md
├── README.md
└── requirements.txt
```

## Features

- Student query classification.
- Structured JSON response generation.
- JSON schema validation.
- Invalid input handling.
- Separate held-out dataset evaluation.
- Automated accuracy calculation.

## Installation

Install Python on your computer.

Install the required dependency:

```bash
pip install -r requirements.txt
```

## How to Run

Run the main application:

```bash
python main.py
```

Run the test program:

```bash
python test_program.py
```

Run the evaluation program:

```bash
python evaluation.py
```

## Testing

The application was tested using:

- 15 original test cases.
- 8 held-out test cases.
- Valid and invalid student messages.
- JSON validation checks.

Actual evaluation results are available in `evaluation_report.md`.

## Limitations

The current application uses offline Python keyword-based classification and simulated responses. It does not use a live AI model.

## Conclusion

This project demonstrates structured student query classification, JSON response generation, validation and evaluation using Python.
