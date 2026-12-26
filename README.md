# PassGuard – Password Strength Checker

## About
PassGuard is a beginner-friendly Python command-line tool that checks password strength using basic rules such as length, lowercase letters, uppercase letters, numbers, and special characters.

It also provides suggestions to help improve password strength.

## Features
- Checks password length.
- Detects lowercase and uppercase letters.
- Checks for numbers and special characters.
- Gives a strength rating: Weak, Medium, or Strong.
- Provides improvement suggestions.
- Uses `getpass` so password input is hidden.

## Requirements
- Python 3
- No external libraries required.

## How to Run

1. Open the project folder in VS Code.
2. Activate your virtual environment.
3. Run:

```bash
python passguard.py
```

## Ethical Note

This project is designed for educational purposes and runs locally on your own machine.

Scanning or attacking systems that you do not own or do not have explicit written permission to test is illegal. Only test systems and data that you own or have proper authorization to assess.

PassGuard is intended for learning password security concepts and should not be used for unauthorized activities.

## Limitations
PassGuard uses basic rule-based checks. Its rating is an educational estimate, not a guarantee that a password is secure. It does not yet check whether a password has appeared in known data breaches.