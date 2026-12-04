
# Structured Output AI Assistant

## Project Description

An offline student service desk message-routing assistant.

## Four Categories

1. Admissions
2. Fees
3. Examinations
4. Laboratory

## Technologies

- Python 3.9+
- JSON
- Python unittest
- CSV

## Execution Mode

Deterministic offline mock implementation.

No real LLM API calls are made.

## Installation

Install Python 3.9 or newer.

No additional dependencies are required.

## Run the Assistant

python service_desk.py

## Run Tests

python -m unittest -v

## Run Evaluation

python evaluation.py

## Output

evaluation.csv

## Known Limitations

- Uses keyword-based classification.
- Does not connect to college databases.
- Does not verify actual examination dates.
- Does not verify actual fee amounts.
- Does not perform actual LLM inference.
