import tkinter as tk
import operations as cal
from collections import Counter

window = tk.Tk()
window.title("Smart Calculator")
window.geometry("380x560")
window.configure(bg="#1e1e2e")
window.resizable(False, False)

# --- Calculator State ---
calculation_history = []
display_var = tk.StringVar(value="0")
expression_var = tk.StringVar(value="Calculator")
first_num = None
operator = None
waiting_for_second = False
second_num = None
result = None
history_visible = False
highlight_enabled = True
number_colors = {}
color_palette = [
    "#a6e3a1",
    "#89b4fa",
    "#f9e2af",
    "#fab387",
    "#cba6f7",
    "#f38ba8",
    "#94e2d5",
    "#f5c2e7",
    "#74c7ec",
    "#b4befe",
    "#eba0ac",
    "#f2cdcd",
]

def get_number_color(number):
    if number not in number_colors:
        index = len(number_colors) % len(color_palette)
        number_colors[number] = color_palette[index]

    return number_colors[number]


def clear_history():
    calculation_history.clear()
    number_colors.clear()
    refresh_history()

def keyboard_input(event):
    if event.keysym in "0123456789" and event.keysym:
        button_click(event.char)

    elif event.char in "+-*/" and event.char:
        op_map = {
            "+": "+",
            "-": "-",
            "*": "×",
            "/": "÷"
            }
        button_click(op_map[event.char])

    elif event.char == "\b":
        button_click("⌫")
    
    elif event.char == "\r":
        button_click("=")

    elif event.char in (".", "%", "="):
        button_click(event.char)

    elif event.keysym == "Escape":
        button_click("C")

def format_number(num):
    if isinstance(num, float) and num.is_integer():
        return str(int(num))
    return str(round(num, 8)) if isinstance(num, float) else str(num)

def set_display(text, error_state_=False):
    """Updates display text and shrinks font if an error message is shown."""
    value_label.config(font=("comic sans ms", 15 if error_state_ else 28, "bold"))
    display_var.set(text)

def toggle_highlight():
    global highlight_enabled

    highlight_enabled = not highlight_enabled

    color = "#39ff14" if highlight_enabled else "#000000"

    highlight_btn.config(
        text="H",
        fg=color,
        activeforeground=color
    )
    refresh_history()

def refresh_history():
    operators = {"+", "-", "×", "÷", "="}

    numbers = [
        word
        for record in calculation_history
        for word in record.split()
        if word not in operators
    ]

    number_counts = Counter(numbers)

    history_list.config(state="normal")
    history_list.delete("1.0", tk.END)

    for record in reversed(calculation_history):
        for word in record.split():

            if highlight_enabled and number_counts[word] > 1:
                color = get_number_color(word)
                tag = f"number_{word}"

                history_list.tag_config(
                    tag,
                    foreground=color,
                    font=("comic sans ms", 13, "bold")
                )

                history_list.insert(tk.END, word, tag)

            else:
                history_list.insert(tk.END, word, ())

            history_list.insert(tk.END, " ", ())

        history_list.insert(tk.END, "\n", ())

    history_list.config(state="disabled")

def toggle_history():
    global history_visible

    if history_visible:
        history_frame.pack_forget()
        window.geometry("380x560")
        history_btn.config(text="History")

    else:
        window.geometry("650x560")

        history_frame.pack(
            side="right",
            fill="y",
            padx=(0, 12)
        )

        refresh_history()
        history_btn.config(text="Hide History")

    history_visible = not history_visible

operation_functions = {
    "+": cal.addition,
    "-": cal.subtraction,
    "×": cal.multiplication,
    "÷": cal.division,
}

def evaluate(num1, op, num2):
    function = operation_functions.get(op)

    if function is None:
        return False, "Error"

    return function(num1, num2)

def button_click(value):
    global first_num, operator, waiting_for_second
    current = display_var.get()

    if "not allowed" in current or current == "Error":
        current = "0"
        set_display("0")

    if value == "C":
        first_num = None
        operator = None
        waiting_for_second = False
        set_display("0")
        expression_var.set("Calculator")

    elif value == "⌫":
        if not waiting_for_second:
            trimmed = current[:-1]
            if trimmed in ("", "-", "-0"):
                set_display("0")
            else:
                set_display(trimmed)

    elif value == "%":
        current = display_var.get()
        number = float(current)
        result = number / 100
        set_display(format_number(result))

    elif value in ("+", "-", "×", "÷"):
        try:
            current_val = float(current)
        except ValueError:
            set_display("Error", error_state_=True)
            return

        if first_num is not None and operator is not None and not waiting_for_second:
            success, result = evaluate(first_num, operator, current_val)
            if success:
                first_num = float(result)
                set_display(format_number(first_num))
            else:
                set_display(result, error_state_=True)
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

    elif value == "=":
        if first_num is not None and operator is not None:
            try:
                second_num = float(current)
            except ValueError:
                set_display("Error", error_state_=True)
                return

            success, result = evaluate(first_num, operator, second_num)
            if success:
                set_display(format_number(result))
                record = (
                    f"{format_number(first_num)} "
                    f"{operator} "
                    f"{format_number(second_num)} = "
                    f"{format_number(result)}"
                )
                calculation_history.append(record)
                refresh_history()
            else:
                set_display(result, error_state_=True)

            expression_var.set("Calculator")
            first_num = None
            operator = None
            waiting_for_second = True

    elif value == ".":
        if waiting_for_second:
            set_display("0.")
            waiting_for_second = False
        elif "." not in current:
            set_display(current + ".")

    else:
        if current == "0" or waiting_for_second:
            set_display(value)
            waiting_for_second = False
        else:
            set_display(current + value)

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

history_btn = tk.Button(
    header,
    text="History",
    font=("comic sans ms", 11),
    bg="#313244",
    fg="#cdd6f4",
    activebackground="#313244",
    activeforeground="#cdd6f4",
    relief=tk.FLAT,
    bd=0,
    cursor="hand2",
    command=toggle_history,
)
history_btn.pack(side="left", padx=(10, 10))

version = tk.Label(
    header,
    text="v2.0",
    font=("comic sans ms", 11),
    bg="#1e1e2e",
    fg="#a6adc8",
)
version.pack(side="right")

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


main_frame = tk.Frame(window, bg="#1e1e2e")
main_frame.pack(fill="both", expand=True)

keypad = tk.Frame(main_frame, bg="#1e1e2e")
keypad.pack(side="left", fill="both", expand=True, padx=12)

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

history_frame = tk.Frame(
    main_frame,
    bg="#313244",
    width=250
)

history_frame.pack_propagate(False)

# --- History Controls ---
history_controls = tk.Frame(
    history_frame,
    bg="#313244"
)

history_controls.pack(
    side="bottom",
    fill="x",
    padx=10,
    pady=(0, 10)
)

# --- Highlight Button ---
highlight_btn = tk.Button(
    history_controls,
    text="H",
    font=("comic sans ms", 12, "bold"),
    width=2,
    bg="#45475a",
    fg="#39ff14",
    activebackground="#45475a",
    activeforeground="#39ff14",
    relief=tk.FLAT,
    bd=0,
    cursor="hand2",
    command=toggle_highlight
)

# --- Clear History Button ---
clear_history_btn = tk.Button(
    history_controls,
    text="C",
    font=("comic sans ms", 12, "bold"),
    width=2,
    bg="#f38ba8",
    fg="#000000",
    activebackground="#eba0ac",
    activeforeground="#000000",
    relief=tk.FLAT,
    bd=0,
    cursor="hand2",
    command=clear_history
)

clear_history_btn.pack(side="right", padx=(5, 0))
highlight_btn.pack(side="right")

# --- History Text ---
history_list = tk.Text(
    history_frame,
    font=("comic sans ms", 13),
    bg="#313244",
    fg="#cdd6f4",
    relief=tk.FLAT,
    bd=0,
    highlightthickness=0,
    wrap="word",
    state="disabled",
    cursor="arrow"
)

history_list.pack(
    side="top",
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

footer = tk.Label(
    window,
    text="Smart Calculator · GUI",
    font=("comic sans ms", 11),
    bg="#1e1e2e",
    fg="#a6adc8",
)
footer.pack(pady=(8, 12))

window.bind("<KeyPress>", keyboard_input)

window.mainloop()