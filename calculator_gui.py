"""
Smart Calculator — GUI Version
Author: Mubeen Akhtar

Run:
    python calculator_gui.py

This version reuses the same idea as the console calculator:
store values, remember the selected operator, calculate,
display the result, and handle errors safely.
"""

import tkinter as tk
from tkinter import messagebox

from calculator import calculate, format_number


class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Calculator — Mubeen Akhtar")
        self.root.geometry("340x520")
        self.root.resizable(False, False)
        self.root.configure(bg="#111827")

        self.current = "0"
        self.previous = None
        self.operator = None
        self.waiting_for_number = False

        self.display = tk.Label(
            root,
            text=self.current,
            font=("Arial", 34, "bold"),
            bg="#111827",
            fg="white",
            anchor="e",
            padx=18,
            pady=28,
        )
        self.display.pack(fill="x")

        self.history_label = tk.Label(
            root,
            text="",
            font=("Arial", 12),
            bg="#111827",
            fg="#9ca3af",
            anchor="e",
            padx=18,
        )
        self.history_label.pack(fill="x")

        buttons = [
            ["C", "⌫", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["+/-", "0", ".", "="],
        ]

        frame = tk.Frame(root, bg="#111827", padx=12, pady=12)
        frame.pack(fill="both", expand=True)

        for row_index, row in enumerate(buttons):
            frame.rowconfigure(row_index, weight=1)
            for col_index, label in enumerate(row):
                frame.columnconfigure(col_index, weight=1)
                is_operator = label in {"/", "*", "-", "+", "=", "%"}
                button = tk.Button(
                    frame,
                    text=label,
                    font=("Arial", 18, "bold"),
                    bg="#f59e0b" if label == "=" else "#1f2937",
                    fg="white" if is_operator else "#f9fafb",
                    activebackground="#374151",
                    activeforeground="white",
                    relief="flat",
                    command=lambda value=label: self.press(value),
                )
                button.grid(
                    row=row_index,
                    column=col_index,
                    sticky="nsew",
                    padx=5,
                    pady=5,
                    ipady=14,
                )

        root.bind("<Key>", self.keyboard)

    def update_display(self):
        self.display.config(text=self.current)

    def press(self, value):
        if value.isdigit():
            self.enter_digit(value)
        elif value == ".":
            self.enter_decimal()
        elif value in {"+", "-", "*", "/", "%"}:
            self.choose_operator(value)
        elif value == "=":
            self.equals()
        elif value == "C":
            self.clear()
        elif value == "⌫":
            self.backspace()
        elif value == "+/-":
            self.toggle_sign()

    def keyboard(self, event):
        if event.char in "0123456789.+-*/%":
            self.press(event.char)
        elif event.keysym in {"Return", "KP_Enter"}:
            self.equals()
        elif event.keysym == "BackSpace":
            self.backspace()
        elif event.keysym == "Escape":
            self.clear()

    def enter_digit(self, digit):
        if self.waiting_for_number or self.current == "0":
            self.current = digit
            self.waiting_for_number = False
        else:
            self.current += digit
        self.update_display()

    def enter_decimal(self):
        if self.waiting_for_number:
            self.current = "0."
            self.waiting_for_number = False
        elif "." not in self.current:
            self.current += "."
        self.update_display()

    def choose_operator(self, operator):
        current_value = float(self.current)

        if self.previous is not None and self.operator and not self.waiting_for_number:
            try:
                result = calculate(self.previous, self.operator, current_value)
            except ZeroDivisionError as error:
                messagebox.showerror("Calculator Error", str(error))
                self.clear()
                return
            self.previous = result
            self.current = format_number(result)
        else:
            self.previous = current_value

        self.operator = operator
        self.waiting_for_number = True
        self.history_label.config(
            text=f"{format_number(self.previous)} {operator}"
        )
        self.update_display()

    def equals(self):
        if self.previous is None or self.operator is None:
            return

        second = float(self.current)
        try:
            result = calculate(self.previous, self.operator, second)
        except ZeroDivisionError as error:
            messagebox.showerror("Calculator Error", str(error))
            self.clear()
            return

        self.history_label.config(
            text=(
                f"{format_number(self.previous)} {self.operator} "
                f"{format_number(second)} ="
            )
        )
        self.current = format_number(result)
        self.previous = None
        self.operator = None
        self.waiting_for_number = True
        self.update_display()

    def clear(self):
        self.current = "0"
        self.previous = None
        self.operator = None
        self.waiting_for_number = False
        self.history_label.config(text="")
        self.update_display()

    def backspace(self):
        if self.waiting_for_number:
            return
        self.current = self.current[:-1]
        if self.current in {"", "-"}:
            self.current = "0"
        self.update_display()

    def toggle_sign(self):
        if self.current != "0":
            self.current = (
                self.current[1:]
                if self.current.startswith("-")
                else "-" + self.current
            )
            self.update_display()


if __name__ == "__main__":
    window = tk.Tk()
    CalculatorApp(window)
    window.mainloop()
