# Smart Calculator

A Python calculator project by **Mubeen Akhtar**, built to master core programming logic.

## Features

- Addition, subtraction, multiplication, and division
- Power (`**`) and modulo/remainder (`%`)
- Percentage calculation with the `percent` command
- Square-root calculation with the `sqrt` command
- View the most recent calculation with the `last` command
- Decimal-number support
- Invalid-input handling
- Division-by-zero protection
- Calculation history
- Previous-answer chaining with `ans`
- Clear-history command
- Optional Tkinter GUI version with keyboard support
- Automated tests

## Project Files

```text
calculator_project/
├── calculator.py       # Console calculator and core logic
├── calculator_gui.py   # Tkinter GUI calculator
├── test_calculator.py  # Automated tests
└── README.md
```

## Run the Console Calculator

```bash
python calculator.py
```

Example:

```text
Enter first number (or command): 10
Enter operator (+, -, *, /, **, %): +
Enter second number: 5
10 + 5 = 15
```

Commands:
- `sqrt` — calculate a square root, for example sqrt(25) = 5
- `percent` — calculate a percentage of a number, for example 10% of 200

- `history` — show previous calculations
- `last` — show only the most recent calculation
- `clear` — clear history and previous answer
- `ans` — use the previous answer as the first number
- `q` — quit

## Run the GUI Calculator

```bash
python calculator_gui.py
```

## Run Tests

```bash
python -m unittest -v
```

## Programming Logic Practiced

- Variables and data types
- User input and type conversion
- `if / elif / else` decision-making
- Functions, parameters, and `return`
- `while` loops
- Lists for calculation history
- Dictionaries for operation dispatch
- `try / except` error handling
- State management in the GUI version

## Core Logic

```text
Input → Store → Decide → Calculate → Display → Repeat
```
