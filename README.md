# Student Grade Calculator

A simple Python application that calculates a student's average marks and assigns a grade based on the average.

## Features

- Calculates the average of student marks.
- Assigns grades from A to E.
- Includes automated tests using pytest.
- Uses Ruff for code formatting and linting.
- Includes GitHub Actions for automatic testing and code checks.

## Requirements

- Python 3.12 or later
- pytest
- Ruff

## Setup

Clone the repository and navigate into the project folder.

Install the dependencies:

```bash
python -m pip install pytest ruff
```

## Run the application

```bash
python main.py
```

## Run tests

```bash
python -m pytest
```

## Check code quality

```bash
ruff check .
```

## Automated checks

GitHub Actions automatically runs the tests and Ruff checks whenever code is pushed or a pull request is opened.