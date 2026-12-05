import tkinter as tk
from collections import Counter
import operations as cal
import ast


class CalculatorApp:
    def __init__(self, window):
        self.window = window
        self.window.title("Smart Calculator")
        self.window.geometry("380x560")
        self.window.configure(bg="#1e1e2e")
        self.window.resizable(False, False)

        # --- Calculator State ---
        self.first_num = None
        self.operator = None
        self.waiting_for_second = False
        self.history_visible = False
        self.highlight_enabled = True
        self.calculation_history = []
        self.number_colors = {}
        self.expression = ""
        self.just_calculated = False
        self.error_state = False

        self.display_var = tk.StringVar(value="0")
        self.expression_var = tk.StringVar(value="Calculator")

        self.color_palette = [
            "#a6e3a1", "#89b4fa", "#f9e2af", "#fab387",
            "#cba6f7", "#f38ba8", "#94e2d5", "#f5c2e7",
            "#74c7ec", "#b4befe", "#eba0ac", "#f2cdcd",
        ]

        self.operation_functions = {
            "+": cal.addition,
            "-": cal.subtraction,
            "×": cal.multiplication,
            "÷": cal.division,
        }

        self.setup_ui()
        self.window.bind("<KeyPress>", self.keyboard_input)

    def setup_ui(self):
        self.create_header()
        self.create_display()
        self.create_keypad()
        self.create_history_panel()
        self.create_footer()

    def evaluate_expression(self, expression):
        tree = ast.parse(expression, mode="eval")
        return self.evaluate_node(tree.body)

    def evaluate_node(self, node):
        if isinstance(node, ast.Constant):
            if type(node.value) in (int, float):
                return node.value

        elif isinstance(node, ast.BinOp):
            left = self.evaluate_node(node.left)
            right = self.evaluate_node(node.right)

            if isinstance(node.op, ast.Add):
                return left + right

            elif isinstance(node.op, ast.Sub):
                return left - right

            elif isinstance(node.op, ast.Mult):
                return left * right

            elif isinstance(node.op, ast.Div):
                return left / right

        elif isinstance(node, ast.UnaryOp):
            operand = self.evaluate_node(node.operand)

            if isinstance(node.op, ast.USub):
                return -operand

            elif isinstance(node.op, ast.UAdd):
                return +operand

        raise ValueError("Unsupported expression")

    def evaluate_expression(self, expression):
        expression = expression.replace("×", "*").replace("÷", "/")

        try:
            tree = ast.parse(expression, mode="eval")
            result = self.evaluate_node(tree.body)
            return True, result

        except ZeroDivisionError:
            return False, "Division by zero is not allowed"

        except SyntaxError:
            return False, "Invalid expression"

        except ValueError:
            return False, "Unsupported expression"

        except OverflowError:
            return False, "Number too large"


    def create_header(self):
        header = tk.Frame(self.window, bg="#1e1e2e")
        header.pack(fill="x", padx=18, pady=(14, 10))

        title = tk.Label(
            header,
            text="📅 Smart Calculator",
            font=("comic sans ms", 14, "bold"),
            bg="#1e1e2e",
            fg="#cdd6f4",
        )
        title.pack(side="left")

        self.history_btn = tk.Button(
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
            command=self.toggle_history,
        )
        self.history_btn.pack(side="left", padx=(10, 10))

        version = tk.Label(
            header,
            text="v3.0",
            font=("comic sans ms", 11),
            bg="#1e1e2e",
            fg="#a6adc8",
        )
        version.pack(side="right")

    def create_display(self):
        display_frame = tk.Frame(self.window, bg="#313244", height=115)
        display_frame.pack(fill="x", padx=16, pady=(0, 14))
        display_frame.pack_propagate(False)

        mode_label = tk.Label(
            display_frame,
            textvariable=self.expression_var,
            font=("comic sans ms", 15),
            bg="#313244",
            fg="#a6adc8",
            anchor="e",
        )
        mode_label.pack(fill="x", padx=16, pady=(12, 0))

        self.value_label = tk.Label(
            display_frame,
            textvariable=self.display_var,
            font=("comic sans ms", 28, "bold"),
            bg="#313244",
            fg="#cdd6f4",
            anchor="e",
        )
        self.value_label.pack(fill="x", padx=16, pady=(4, 12))

        # --- Keypad ---

    def create_keypad(self):
        self.main_frame = tk.Frame(self.window, bg="#1e1e2e")
        self.main_frame.pack(fill="both", expand=True)

        keypad = tk.Frame(self.main_frame, bg="#1e1e2e")
        keypad.pack(side="left", fill="both", expand=True, padx=12)

        for c in range(4):
            keypad.columnconfigure(c, weight=1, uniform="col")
        for r in range(6):
            keypad.rowconfigure(r, weight=1, uniform="row")

        buttons = [
        ("C", 0, 0, 1, "#f38ba8", "#1e1e2e"),
        ("⌫", 0, 1, 1, "#313244", "#cdd6f4"),
        ("(", 0, 2, 1, "#89b4fa", "#1e1e2e"),
        (")", 0, 3, 1, "#89b4fa", "#1e1e2e"),

        ("7", 1, 0, 1, "#313244", "#cdd6f4"),
        ("8", 1, 1, 1, "#313244", "#cdd6f4"),
        ("9", 1, 2, 1, "#313244", "#cdd6f4"),
        ("÷", 1, 3, 1, "#89b4fa", "#1e1e2e"),

        ("4", 2, 0, 1, "#313244", "#cdd6f4"),
        ("5", 2, 1, 1, "#313244", "#cdd6f4"),
        ("6", 2, 2, 1, "#313244", "#cdd6f4"),
        ("×", 2, 3, 1, "#89b4fa", "#1e1e2e"),

        ("1", 3, 0, 1, "#313244", "#cdd6f4"),
        ("2", 3, 1, 1, "#313244", "#cdd6f4"),
        ("3", 3, 2, 1, "#313244", "#cdd6f4"),
        ("-", 3, 3, 1, "#89b4fa", "#1e1e2e"),

        ("%", 4, 0, 1, "#313244", "#cdd6f4"),
        ("0", 4, 1, 1, "#313244", "#cdd6f4"),
        (".", 4, 2, 1, "#313244", "#cdd6f4"),
        ("+", 4, 3, 1, "#89b4fa", "#1e1e2e"),

        ("=", 5, 0, 4, "#a6e3a1", "#1e1e2e"),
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
                command=lambda v=label: self.button_click(v),
            )
            btn.grid(row=r, column=c, columnspan=span, sticky="nsew", padx=5, pady=5)

    def create_history_panel(self):
        self.history_frame = tk.Frame(self.main_frame, bg="#313244", width=250)
        self.history_frame.pack_propagate(False)

        history_controls = tk.Frame(self.history_frame, bg="#313244")
        history_controls.pack(side="bottom", fill="x", padx=10, pady=(0, 10))

        self.highlight_btn = tk.Button(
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
            command=self.toggle_highlight,
        )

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
            command=self.clear_history,
        )
        clear_history_btn.pack(side="right", padx=(5, 0))
        self.highlight_btn.pack(side="right")

        self.history_list = tk.Text(
            self.history_frame,
            font=("comic sans ms", 13),
            bg="#313244",
            fg="#cdd6f4",
            relief=tk.FLAT,
            bd=0,
            highlightthickness=0,
            wrap="word",
            state="disabled",
            cursor="arrow",
        )
        self.history_list.pack(side="top", fill="both", expand=True, padx=10, pady=10)

    def create_footer(self):
        footer = tk.Label(
            self.window,
            text="Smart Calculator · GUI",
            font=("comic sans ms", 11),
            bg="#1e1e2e",
            fg="#a6adc8",
        )
        footer.pack(pady=(8, 12))

    # --- Logic Methods ---
    def get_number_color(self, number):
        if number not in self.number_colors:
            index = len(self.number_colors) % len(self.color_palette)
            self.number_colors[number] = self.color_palette[index]
        return self.number_colors[number]

    def clear_history(self):
        self.calculation_history.clear()
        self.number_colors.clear()
        self.refresh_history()

    def keyboard_input(self, event):
        if event.char in "0123456789" and event.char:
            self.button_click(event.char)
        elif event.char in "+-*/" and event.char:
            op_map = {"+": "+", "-": "-", "*": "×", "/": "÷"}
            self.button_click(op_map[event.char])
        elif event.keysym == "BackSpace":
            self.button_click("⌫")
        elif event.keysym == "Return":
            self.button_click("=")
        elif event.char in (".", "%", "="):
            self.button_click(event.char)
        elif event.keysym == "Escape":
            self.button_click("C")

    def format_number(self, num):
        if isinstance(num, float) and num.is_integer():
            return str(int(num))
        return str(round(num, 8)) if isinstance(num, float) else str(num)

    def set_display(self, text, error_state_=False):
        self.value_label.config(font=("comic sans ms", 15 if error_state_ else 28, "bold"))
        self.display_var.set(text)

    def toggle_highlight(self):
        self.highlight_enabled = not self.highlight_enabled
        color = "#39ff14" if self.highlight_enabled else "#000000"
        self.highlight_btn.config(text="H", fg=color, activeforeground=color)
        self.refresh_history()

    def refresh_history(self):
        operators = {"+", "-", "×", "÷", "="}
        numbers = [
            word
            for record in self.calculation_history
            for word in record.split()
            if word not in operators
        ]
        number_counts = Counter(numbers)

        self.history_list.config(state="normal")
        self.history_list.delete("1.0", tk.END)

        for record in reversed(self.calculation_history):
            for word in record.split():
                if self.highlight_enabled and number_counts[word] > 1:
                    color = self.get_number_color(word)
                    tag = f"number_{word}"
                    self.history_list.tag_config(
                        tag, foreground=color, font=("comic sans ms", 13, "bold")
                    )
                    self.history_list.insert(tk.END, word, tag)
                else:
                    self.history_list.insert(tk.END, word, ())
                self.history_list.insert(tk.END, " ", ())
            self.history_list.insert(tk.END, "\n", ())

        self.history_list.config(state="disabled")

    def toggle_history(self):
        self.history_visible = not self.history_visible
        if self.history_visible:
            self.window.geometry("650x560")
            self.history_frame.pack(side="right", fill="y", padx=(0, 12))
            self.refresh_history()
            self.history_btn.config(text="Hide History")
        else:
            self.history_frame.pack_forget()
            self.window.geometry("380x560")
            self.history_btn.config(text="History")

    def evaluate(self, num1, op, num2):
        function = self.operation_functions.get(op)
        if function is None:
            return False, "Error"
        return function(num1, num2)

    def button_click(self, value):
        current = self.display_var.get()
        if "not allowed" in current or current == "Error":
            current = "0"
            self.set_display("0")
            self.first_num = None
            self.operator = None
            self.waiting_for_second = False

        if value == "C":
            self.first_num = None
            self.operator = None
            self.waiting_for_second = False
            self.set_display("0")
            self.expression_var.set("Calculator")
        elif value == "⌫":
            if not self.waiting_for_second:
                trimmed = current[:-1]
                self.set_display("0" if trimmed in ("", "-", "-0") else trimmed)
        elif value == "%":
            if self.waiting_for_second and self.operator is not None:
                return
            try:
                self.set_display(self.format_number(float(current) / 100))
            except ValueError:
                self.set_display("Error", error_state_=True)
        elif value in ("+", "-", "×", "÷"):
            try:
                current_val = float(current)
            except ValueError:
                self.set_display("Error", error_state_=True)
                return
            if self.first_num is not None and self.operator is not None:
                if not self.waiting_for_second:
                    success, result = self.evaluate(self.first_num, self.operator, current_val)
                    if success:
                        self.first_num = float(result)
                        self.set_display(self.format_number(result))
                    else:
                        self.set_display(result, error_state_=True)
                        self.expression_var.set("Calculator")
                        self.first_num = None
                        self.operator = None
                        self.waiting_for_second = True
                        return
            else:
                self.first_num = current_val
            self.operator = value
            self.waiting_for_second = True
            self.expression_var.set(f"{self.format_number(self.first_num)} {self.operator}")
        elif value == "=":
            if self.first_num is not None and self.operator is not None and not self.waiting_for_second:
                try:
                    second_num = float(current)
                except ValueError:
                    self.set_display("Error", error_state_=True)
                    return
                success, result = self.evaluate(self.first_num, self.operator, second_num)
                if success:
                    self.set_display(self.format_number(result))
                    record = (
                        f"{self.format_number(self.first_num)} "
                        f"{self.operator} "
                        f"{self.format_number(second_num)} = "
                        f"{self.format_number(result)}"
                    )
                    self.calculation_history.append(record)
                    self.refresh_history()
                else:
                    self.set_display(result, error_state_=True)
                self.expression_var.set("Calculator")
                self.first_num = None
                self.operator = None
                self.waiting_for_second = True
        elif value == ".":
            if self.waiting_for_second:
                self.set_display("0.")
                self.waiting_for_second = False
            elif "." not in current:
                self.set_display(current + ".")
        elif value in "0123456789" and len(value) == 1:
            if current == "0" or self.waiting_for_second:
                self.set_display(value)
                self.waiting_for_second = False
            else:
                self.set_display(current + value)


if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()
