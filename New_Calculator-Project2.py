import tkinter as tk
from tkinter import messagebox
import math

class AdvancedCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Advance Calculator")
        self.root.geometry("400x600")
        self.root.configure(bg="#EFE9F6")  # Dark theme background
        self.root.resizable(False, False)

        # Track the current expression string
        self.expression = ""

        # Calculator Display Entry Window
        self.display = tk.Entry(
            root, 
            font=("Arial", 24, "bold"), 
            bg="#491F8C", 
            fg="#2e2d2d", 
            bd=0, 
            justify="right"
        )
        self.display.pack(fill="both", ipadx=8, ipady=30, padx=10, pady=15)

        # Setup Button layout
        self.create_buttons()

    def create_buttons(self):
        # Frame container for buttons
        button_frame = tk.Frame(self.root, bg="#F5EAE6")
        button_frame.pack(fill="both", expand=True)

        # Configured Button grid mapping
        buttons = [
            ('C', 1, 0, '#d9534f'), ('(', 1, 1, '#5bc0de'), (')', 1, 2, '#5bc0de'), ('/', 1, 3, '#f0ad4e'),
            ('sin', 2, 0, '#4b4b4b'), ('7', 2, 1, '#2e2e2e'), ('8', 2, 2, '#2e2e2e'), ('*', 2, 3, '#f0ad4e'),
            ('cos', 3, 0, '#4b4b4b'), ('4', 3, 1, '#2e2e2e'), ('5', 3, 2, '#2e2e2e'), ('-', 3, 3, '#f0ad4e'),
            ('tan', 4, 0, '#4b4b4b'), ('1', 4, 1, '#2e2e2e'), ('2', 4, 2, '#2e2e2e'), ('+', 4, 3, '#f0ad4e'),
            ('sqrt', 5, 0, '#4b4b4b'), ('0', 5, 1, '#2e2e2e'), ('.', 5, 2, '#2e2e2e'), ('=', 5, 3, '#5cb85c'),
            ('log', 6, 0, '#4b4b4b'), ('^', 6, 1, '#4b4b4b'), ('!', 6, 2, '#4b4b4b'), ('pi', 6, 3, '#4b4b4b'),
            ('9', 2, 4, '#2e2e2e'), ('6', 3, 4, '#2e2e2e'), ('3', 4, 4, '#2e2e2e'), ('⌫', 1, 4, '#d9534f')
        ]

        # Readjust column and row weights for consistent proportions
        for i in range(5):
            button_frame.columnconfigure(i, weight=1)
        for i in range(1, 7):
            button_frame.rowconfigure(i, weight=1)

        # Place buttons in GUI window 
        for (text, row, col, color) in buttons:
            btn = tk.Button(
                button_frame, 
                text=text, 
                font=("Arial", 14, "bold"),
                bg=color, 
                fg="#ffffff", 
                activebackground="#23EC29",
                activeforeground="#2A2828",
                bd=0,
                command=lambda t=text: self.on_button_click(t)
            )
            # Span equals across appropriate grid room if needed or default placement
            btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

    def on_button_click(self, char):
        if char == 'C':
            self.expression = ""
            self.update_display("0")
        elif char == '⌫':
            self.expression = self.expression[:-1]
            self.update_display(self.expression if self.expression else "0")
        elif char == '=':
            self.calculate_result()
        elif char in ['sin', 'cos', 'tan', 'sqrt', 'log']:
            # Format explicitly for mathematical string parsing
            self.expression += f"math.{char}("
            self.update_display(self.expression)
        elif char == 'pi':
            self.expression += "math.pi"
            self.update_display(self.expression)
        elif char == '^':
            self.expression += "**"
            self.update_display(self.expression)
        elif char == '!':
            self.expression += "math.factorial("
            self.update_display(self.expression)
        else:
            self.expression += str(char)
            self.update_display(self.expression)

    def update_display(self, text):
        # Format the visual string to look cleaner for the user
        display_text = text.replace('math.', '').replace('**', '^')
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, display_text)

    def calculate_result(self):
        try:
            # Handle open brackets seamlessly 
            open_bracket_count = self.expression.count('(')
            close_bracket_count = self.expression.count(')')
            if open_bracket_count > close_bracket_count:
                self.expression += ')' * (open_bracket_count - close_bracket_count)

            # Safely evaluate the math string expression
            result = eval(self.expression, {"__builtins__": None}, {"math": math})
            
            # Format floating points nicely
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            elif isinstance(result, float):
                result = round(result, 8)

            self.update_display(str(result))
            self.expression = str(result)
        except ZeroDivisionError:
            messagebox.showerror("Math Error", "Cannot divide by zero.")
            self.expression = ""
            self.update_display("0")
        except Exception:
            messagebox.showerror("Error", "Invalid Expression Entry.")
            self.expression = ""
            self.update_display("0")

if __name__ == "__main__":
    root = tk.Tk()
    app = AdvancedCalculator(root)
    root.mainloop()
