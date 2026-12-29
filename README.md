# PassGuard – Password Strength Checker

## About

PassGuard is a Python command-line application that evaluates password strength using character composition, password length, entropy estimation, and common-pattern detection.

It provides a strength rating and suggestions to help users understand password weaknesses.

## Features

### Week 1 – Basic Password Analysis
- Checks password length.
- Detects lowercase and uppercase letters.
- Checks for digits and special characters.
- Classifies passwords as Weak, Medium, or Strong.
- Provides improvement suggestions.
- Uses Python's `getpass` module to hide password input.

### Week 2 – Advanced Password Analysis
- Estimates password entropy in bits using `length × log2(pool_size)`.
- Detects common passwords and dictionary words using `common.txt`.
- Detects predictable keyboard sequences such as `qwerty` and `1234`.
- Identifies repeated characters.
- Detects year patterns such as `2004` and `2024`.
- Reduces the strength score when predictable patterns are detected.
- Estimates theoretical guessing time based on entropy.
- Includes automated unit tests using `pytest`.

## Technologies Used
- Python
- Math and Regular Expressions
- Pytest
- Git and GitHub

## Project Structure

```text
PassGuard/
├── passguard.py
├── common.txt
├── test_passguard.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Requirements
- Python 3
- Pytest

## Installation

Clone the repository:

```bash
git clone https://github.com/annsunil/PassGuard.git
```

Navigate to the project folder:

```bash
cd PassGuard
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

```bash
python passguard.py
```

## Running Tests

Run the automated test suite:

```bash
pytest -v
```

The project currently includes 10 automated tests covering password strength, common passwords, keyboard sequences, repeated characters, year detection, entropy calculation, and guessing-time estimation.

## Limitations
- Entropy is a theoretical estimate based on character categories and length.
- Predictable patterns can make a password easier to guess than its entropy value suggests.
- Guessing-time estimates depend on an assumed guessing speed and are not real-world guarantees.
- The common-password list is limited to entries in `common.txt`.
- PassGuard does not currently check whether a password has appeared in known data breaches.

## Ethical Note

This project is designed for educational purposes and runs locally. Use fictional test passwords during demonstrations. Only test systems and data that you own or have explicit authorization to assess.

PassGuard is intended for learning password security concepts and should not be used for unauthorized activities.



## Internship

This project was built during the remote [cybersecurity internship](https://www.skill-me-intern.in/internships/cybersecurity?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe cybersecurity internship](https://img.shields.io/static/v1?label=SkillMe&message=cybersecurity%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=4479)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=4479