"""
Smart Calculator — Console Project
Author: Mubeen Akhtar

A Python calculator built to master programming logic:
variables, input, conditionals, functions, loops, lists,
dictionaries, and error handling.

Run:
    python calculator.py

Commands inside the calculator:
    history  -> show previous calculations
    clear    -> clear history
    ans      -> use the previous answer as the first number
    q        -> quit
"""

import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def power(a, b):
    return a ** b


def modulo(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot calculate modulo by zero.")
    return a % b
def percentage_of(number, percentage):
    """Return a percentage of a number. Example: 10% of 200 = 20."""
    return number * percentage / 100


def square_root(number):
    """Return the square root of a number. Example: sqrt(25) = 5."""
    if number < 0:
        raise ValueError("Cannot calculate square root of a negative number.")
    return math.sqrt(number)

def get_last_calculation(history):
    """Return the most recent calculation, or None if history is empty."""
    if not history:
        return None
    return history[-1]


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
    "**": power,
    "%": modulo,
}


def calculate(first, operator, second):
    """Calculate using the selected operation.

    Raises:
        ValueError: if the operator is not supported.
        ZeroDivisionError: for division/modulo by zero.
    """
    if operator not in OPERATIONS:
        raise ValueError(f"Invalid operator: {operator}")
    return OPERATIONS[operator](first, second)


def format_number(number):
    """Display 15.0 as 15 and keep decimals such as 2.5."""
    if float(number).is_integer():
        return str(int(number))
    return str(round(number, 10))


def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        value = input(prompt).strip()
        try:
            return float(value)
        except ValueError:
            print("Invalid number. Please enter something like 12 or 3.5")


def show_history(history):
    if not history:
        print("No calculations yet.\n")
        return

    print("\n--- Calculation History ---")
    for index, item in enumerate(history, start=1):
        print(f"{index}. {item}")
    print()


def main():
    history = []
    last_answer = None

    print("=" * 42)
    print("        SMART CALCULATOR")
    print("=" * 42)
    print("Operations: +  -  *  /  **  %")
    print("Commands: sqrt | percent | history | last | clear | ans | q\n")

    while True:
        first_input = input("Enter first number (or command): ").strip().lower()

        if first_input == "q":
            print("Goodbye, Mobin!")
            break

        if first_input == "history":
            show_history(history)
            continue

        if first_input == "last":
            last_calculation = get_last_calculation(history)
            if last_calculation is None:
                print("No calculations yet.\n")
            else:
                print(f"Last calculation: {last_calculation}\n")
            continue

            if first_input == "clear":
                history.clear()
                last_answer = None
                print("History cleared.\n")
                continue
        if first_input == "percent":
            number = get_number("Enter the full number: ")
            percentage = get_number("Enter the percentage: ")
            result = percentage_of(number, percentage)
            calculation = (
                f"{format_number(percentage)}% of {format_number(number)} "
                f"= {format_number(result)}"
            )
            print(calculation + "\n")
            history.append(calculation)
            last_answer = result
            continue
        if first_input == "sqrt":
            number = get_number("Enter the number: ")
            try:
                result = square_root(number)
            except ValueError as error:
                print(f"Error: {error}\n")
                continue
            calculation = f"sqrt({format_number(number)}) = {format_number(result)}"
            print(calculation + "\n")
            history.append(calculation)
            last_answer = result
            continue
        if first_input == "ans":
            
            
            if last_answer is None:
                print("No previous answer yet.\n")
                continue
            first = last_answer
            print(f"Using previous answer: {format_number(first)}")
        else:
            try:
                first = float(first_input)
            except ValueError:
                print("Invalid number or command. Try again.\n")
                continue

        operator = input("Enter operator (+, -, *, /, **, %): ").strip()
        if operator not in OPERATIONS:
            print("Invalid operator. Please use +, -, *, /, ** or %.\n")
            continue

        second = get_number("Enter second number: ")

        try:
            result = calculate(first, operator, second)
        except ZeroDivisionError as error:
            print(f"Error: {error}\n")
            continue

        calculation = (
            f"{format_number(first)} {operator} {format_number(second)} "
            f"= {format_number(result)}"
        )
        print(calculation + "\n")

        history.append(calculation)
        last_answer = result


if __name__ == "__main__":
    main()
