# Password Strength Checker

A type-annotated Python CLI utility that evaluates password strength as **Weak**, **Moderate**, or **Strong** based on length and character-class diversity.

**Author:** Aditya Gupta

---

## Features

- Checks four character categories: lowercase letters, uppercase letters, digits, and non-whitespace special characters.
- Uses Python type annotations (`str`, `None`) for clear function signatures.
- Classifies passwords into `Strong`, `Moderate`, or `Weak` using length and diversity score.
- Zero external dependencies (Python standard library only).

---

## Project Structure

```text
password-strength-checker/
├── password_strength_checker.py   # Main Python script
├── README.md                      # Project overview and usage instructions
├── PROJECT_REPORT.pdf             # Formatted PDF project report
└── .gitignore                     # Standard Python ignore rules
```

---

## Classification Rules

Each password earns up to **4 category points** (`score`): lowercase, uppercase, digit, and non-whitespace special character (anything not in ASCII `a-z`, `A-Z`, `0-9`, and not whitespace).

| Rating | Condition |
| :--- | :--- |
| **Strong** | Length ≥ 8 **and** `score == 4` |
| **Moderate** | Length ≥ 6 **and** `score >= 2` (when not Strong) |
| **Weak** | All other passwords |

---

## Requirements

- Python 3.x

---

## Usage

```bash
python3 password_strength_checker.py
```

### Sample Test Runs

| Input Password | Length | Score | Output |
| :--- | :---: | :---: | :--- |
| `Abc@1234` | 8 | 4 | `The password strength is: Strong` |
| `abc123` | 6 | 2 | `The password strength is: Moderate` |
| `weak` | 4 | 1 | `The password strength is: Weak` |

---

## Notes & Limitations

- Evaluates structural complexity only — does not check against common/breached password dictionaries, keyboard walks, or repeated patterns.
- Uses `input()` directly, which echoes typed characters to the terminal (unlike `getpass.getpass()`).
- Whitespace characters are excluded from the special-character check.

---

## Author

**Aditya Gupta**
GitHub: [@adityagupta8136-create](https://github.com/adityagupta8136-create)
