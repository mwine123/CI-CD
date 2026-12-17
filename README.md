# Learning CI/CD with GitHub Actions

## Project Overview

This project is part of my hands-on journey into Continuous Integration and Continuous Deployment (CI/CD).

I started by building a simple Python Cows and Bulls game and then created an automated testing pipeline using GitHub Actions.

The goal is to understand how CI/CD works by implementing each concept step by step rather than simply following tutorials.

## Technologies & Tools

- Python 3.12
- Git & GitHub
- GitHub Actions
- YAML
- pytest
- Ubuntu (GitHub-hosted runner)

## Project Structure

```text
CI-CD/
├── .github/
│   └── workflows/
│       └── auto.yml
├── game.py
├── test_game.py
├── README.md
└── .gitignore
```

## 1. Building the Python Application

I created a simple Cows and Bulls number-guessing game in Python.

The game includes a `compare_numbers()` function that compares a secret number against a user's guess and calculates:

- **Cows:** Correct digits in the correct positions.
- **Bulls:** Correct digits in the wrong positions.

This application serves as the project on which I am practising automated testing and CI/CD.

## 2. Automated Testing with pytest

I created a separate test file, `test_game.py`, to test the application's comparison logic.

Using pytest, I wrote three tests to check the behaviour of the comparison function.

I initially encountered a failing test while developing the comparison logic. I investigated the issue, corrected the logic and reran the tests.

**Final test result:**

```text
3 passed
```

To execute the tests locally:

```bash
pytest -v
```

## 3. Creating My First GitHub Actions Pipeline

After successfully running the tests locally, I created a GitHub Actions workflow to automate the testing process.

Workflow location:

```text
.github/workflows/auto.yml
```

The workflow uses the following components:

| Component | Purpose |
|---|---|
| `ubuntu-latest` | Provides the GitHub-hosted runner |
| `actions/checkout@v4` | Checks out the repository |
| `actions/setup-python@v5` | Sets up Python 3.12 |
| `pip install pytest` | Installs the testing dependency |
| `pytest -v` | Executes the automated tests |

### Pipeline Execution

The workflow successfully executed on GitHub Actions.

The pipeline automatically set up the environment, installed pytest and executed the tests.

**Observed execution times:**
- Test execution: approximately 7 seconds.
- Complete workflow: approximately 11 seconds.

The tests passed successfully in the GitHub Actions environment.

## 4. What I've Learned So Far

Through this project, I have gained practical experience with:

- Understanding the basic purpose of CI/CD.
- Understanding the structure of a GitHub Actions workflow.
- Writing YAML workflow configurations.
- Using GitHub-hosted Ubuntu runners.
- Checking out repositories using GitHub Actions.
- Setting up Python environments in CI.
- Installing dependencies automatically.
- Writing automated tests using pytest.
- Debugging failing tests.
- Running tests locally and through GitHub Actions.
- Understanding how automated testing fits into Continuous Integration.

## Project Status

**Currently learning and building.**

This project is ongoing. I will continue expanding the pipeline as I learn more CI/CD concepts and tools.

New implementations, lessons and milestones will be documented here as the project progresses.
