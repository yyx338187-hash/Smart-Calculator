import tkinter as tk
import operations as cal

window = tk.Tk()
window.title("Smart Calculator")
window.geometry("380x560")
window.configure(bg="#1e1e2e")
window.resizable(False, False)

# --- Calculator State ---
display_var = tk.StringVar(value="0")
expression_var = tk.StringVar(value="Calculator")
first_num = None
operator = None
waiting_for_second = False

def format_number(num):
    if isinstance(num, float) and num.is_integer():
        return str(int(num))
    return str(round(num, 8)) if isinstance(num, float) else str(num)

def set_display(text, is_error=False):
    """Updates display text and shrinks font if an error message is shown."""
    value_label.config(font=("comic sans ms", 15 if is_error else 28, "bold"))
    display_var.set(text)

def evaluate(num1, op, num2):
    """Helper to call operations.py cleanly."""
    if op == "+":
        return cal.addition(num1, num2)
    elif op == "-":
        return cal.subtraction(num1, num2)
    elif op == "×":
        return cal.multiplication(num1, num2)
    elif op == "÷":
        return cal.division(num1, num2)
    return False, "Error"

def button_click(value):
    global first_num, operator, waiting_for_second
    current = display_var.get()

    # Reset error state on any new button press
    if "not allowed" in current or current == "Error":
        current = "0"
        set_display("0")

    # 1. Clear
    if value == "C":
        first_num = None
        operator = None
        waiting_for_second = False
        set_display("0")
        expression_var.set("Calculator")

    # 2. Backspace (Fix #2: handles negative numbers safely)
    elif value == "⌫":
        if not waiting_for_second:
            trimmed = current[:-1]
            if trimmed in ("", "-", "-0"):
                set_display("0")
            else:
                set_display(trimmed)

    # 3. Percentage (Reserved for Day 26)
    elif value == "%":
        pass

    # 4. Operators (Fix #1 & #3: supports consecutive calculations + try/except)
    elif value in ("+", "-", "×", "÷"):
        try:
            current_val = float(current)
        except ValueError:
            set_display("Error", is_error=True)
            return

        # If a previous operation is pending and a second number was entered, calculate it first
        if first_num is not None and operator is not None and not waiting_for_second:
            success, result = evaluate(first_num, operator, current_val)
            if success:
                first_num = float(result)
                set_display(format_number(first_num))
            else:
                set_display(result, is_error=True)
                expression_var.set("Calculator")
                first_num = None
                operator = None
                waiting_for_second = True
                return
        else:
            first_num = current_val

        operator = value
        waiting_for_second = True
        expression_var.set(f"{format_number(first_num)} {operator}")

    # 5. Equals (Fix #3: safe float conversion)
    elif value == "=":
        if first_num is not None and operator is not None:
            try:
                second_num = float(current)
            except ValueError:
                set_display("Error", is_error=True)
                return

            success, result = evaluate(first_num, operator, second_num)
            if success:
                set_display(format_number(result))
            else:
                set_display(result, is_error=True)

            expression_var.set("Calculator")
            first_num = None
            operator = None
            waiting_for_second = True

    # 6. Decimal Point
    elif value == ".":
        if waiting_for_second:
            set_display("0.")
            waiting_for_second = False
        elif "." not in current:
            set_display(current + ".")

    # 7. Digits (0-9)
    else:
        if current == "0" or waiting_for_second:
            set_display(value)
            waiting_for_second = False
        else:
            set_display(current + value)

# --- Header ---
header = tk.Frame(window, bg="#1e1e2e")
header.pack(fill="x", padx=18, pady=(14, 10))

title = tk.Label(
    header,
    text="📅 Smart Calculator",
    font=("comic sans ms", 14, "bold"),
    bg="#1e1e2e",
    fg="#cdd6f4",
)
title.pack(side="left")

version = tk.Label(
    header,
    text="v2.0",
    font=("comic sans ms", 11),
    bg="#1e1e2e",
    fg="#a6adc8",
)
version.pack(side="right")

# --- Display Box ---
display_frame = tk.Frame(window, bg="#313244", height=115)
display_frame.pack(fill="x", padx=16, pady=(0, 14))
display_frame.pack_propagate(False)

mode_label = tk.Label(
    display_frame,
    textvariable=expression_var,
    font=("comic sans ms", 15),
    bg="#313244",
    fg="#a6adc8",
    anchor="e",
)
mode_label.pack(fill="x", padx=16, pady=(12, 0))

value_label = tk.Label(
    display_frame,
    textvariable=display_var,
    font=("comic sans ms", 28, "bold"),
    bg="#313244",
    fg="#cdd6f4",
    anchor="e",
)
value_label.pack(fill="x", padx=16, pady=(4, 12))

# --- Keypad ---
keypad = tk.Frame(window, bg="#1e1e2e")
keypad.pack(fill="both", expand=True, padx=12)

for c in range(4):
    keypad.columnconfigure(c, weight=1, uniform="col")
for r in range(5):
    keypad.rowconfigure(r, weight=1, uniform="row")

buttons = [
    ("C", 0, 0, 1, "#f38ba8", "#1e1e2e"),
    ("⌫", 0, 1, 1, "#313244", "#cdd6f4"),
    ("%", 0, 2, 1, "#313244", "#cdd6f4"),
    ("÷", 0, 3, 1, "#89b4fa", "#1e1e2e"),
    ("7", 1, 0, 1, "#313244", "#cdd6f4"),
    ("8", 1, 1, 1, "#313244", "#cdd6f4"),
    ("9", 1, 2, 1, "#313244", "#cdd6f4"),
    ("×", 1, 3, 1, "#89b4fa", "#1e1e2e"),
    ("4", 2, 0, 1, "#313244", "#cdd6f4"),
    ("5", 2, 1, 1, "#313244", "#cdd6f4"),
    ("6", 2, 2, 1, "#313244", "#cdd6f4"),
    ("-", 2, 3, 1, "#89b4fa", "#1e1e2e"),
    ("1", 3, 0, 1, "#313244", "#cdd6f4"),
    ("2", 3, 1, 1, "#313244", "#cdd6f4"),
    ("3", 3, 2, 1, "#313244", "#cdd6f4"),
    ("+", 3, 3, 1, "#89b4fa", "#1e1e2e"),
    ("0", 4, 0, 2, "#313244", "#cdd6f4"),
    (".", 4, 2, 1, "#313244", "#cdd6f4"),
    ("=", 4, 3, 1, "#a6e3a1", "#1e1e2e"),
]

for label, r, c, span, bg, fg in buttons:
    btn = tk.Button(
        keypad,
        text=label,
        font=("comic sans ms", 16, "bold"),
        bg=bg,
        fg=fg,
        activebackground=bg,
        activeforeground=fg,
        relief=tk.FLAT,
        bd=0,
        cursor="hand2",
        command=lambda v=label: button_click(v),
    )
    btn.grid(row=r, column=c, columnspan=span, sticky="nsew", padx=5, pady=5)

footer = tk.Label(
    window,
    text="Smart Calculator · GUI",
    font=("comic sans ms", 11),
    bg="#1e1e2e",
    fg="#a6adc8",
)
footer.pack(pady=(8, 12))

window.mainloop()