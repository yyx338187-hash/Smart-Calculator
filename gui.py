import tkinter as tk
from collections import Counter
import operations as cal
import ast
import re

class CalculatorApp:
    def __init__(self, window):
        self.window = window
        self.window.title("Smart Calculator")
        self.window.geometry("380x560")
        self.window.configure(bg="#1e1e2e")
        self.window.resizable(False, False)

        # --- Calculator State ---
        self.history_visible = False
        self.highlight_enabled = True
        self.newest_first = True
        self.calculation_history = []
        self.number_colors = {}
        self.expression = ""
        self.just_calculated = False
        self.error_state = False
        self.help_visible = False
        self.animating = False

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
        expression = expression.replace("%", "/100")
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

        self.help_btn = tk.Button(
            header,
            text="🛈",
            font=("Segoe UI Symbol", 12, "bold"),
            width=2,
            bg="#313244",
            fg="#89b4fa",
            activebackground="#313244",
            activeforeground="#89b4fa",
            relief=tk.FLAT,
            bd=0,
            cursor="hand2",
            command=self.toggle_help
        )

        self.help_btn.pack(side="right", padx=(0, 2))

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

        self.sort_btn = tk.Button(
            history_controls,
            text="↑",
            font=("comic sans ms", 12, "bold"),
            width=2,
            bg="#45475a",
            fg="#89b4fa",
            activebackground="#45475a",
            activeforeground="#89b4fa",
            relief=tk.FLAT,
            bd=0,
            cursor="hand2",
            command=self.toggle_sort
        )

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
        self.sort_btn.pack(side="right", padx=(0, 5))

        self.help_frame = tk.Frame(
            self.history_frame,
            bg="#45475a"
        )

        explanations = [
            "↑ — Newest calculations first",
            "↓ — Oldest calculations first",
            "H — Toggle repeated-number highlighting",
            "C — Clear all calculation history"
        ]

        for explanation in explanations:
            tk.Label(
                self.help_frame,
                text=explanation,
                font=("comic sans ms", 10),
                bg="#45475a",
                fg="#cdd6f4",
                anchor="w",
                justify="left",
                wraplength=210
        ).pack(fill="x", padx=8, pady=3)
        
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
        elif event.char in (".", "%", "=", "(", ")"):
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

    def toggle_sort(self):
        self.newest_first = not self.newest_first

        self.sort_btn.config(
            text="↑" if self.newest_first else "↓"
        )

        self.refresh_history()

    def refresh_history(self):
            pattern = r"(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?"

            numbers = [
                number
                for record in self.calculation_history
                for number in re.findall(pattern, record)
            ]

            number_counts = Counter(numbers)

            self.history_list.config(state="normal")
            self.history_list.delete("1.0", tk.END)

            if self.newest_first:
                records = reversed(self.calculation_history)
            else:
                records = self.calculation_history

            for record in records:
                tokens = re.findall(pattern + r"|.", record)

                for word in tokens:
                    if (
                        self.highlight_enabled
                        and number_counts[word] > 1
                    ):
                        color = self.get_number_color(word)
                        tag = f"number_{word}"

                        self.history_list.tag_config(
                            tag,
                            foreground=color,
                            font=("comic sans ms", 13, "bold")
                        )

                        self.history_list.insert(tk.END, word, tag)

                    else:
                        self.history_list.insert(tk.END, word, ())

                self.history_list.insert(tk.END, "\n", ())

            self.history_list.config(state="disabled")

    def toggle_history(self):
        if self.animating:
            return

        self.history_visible = not self.history_visible
        self.animating = True

        if self.history_visible:
            self.history_frame.pack(
                side="right",
                fill="y",
                padx=(0, 12)
            )

            self.refresh_history()
            self.history_btn.config(text="Hide History")
            self.animate_history(650)

        else:
            self.history_btn.config(text="History")
            self.animate_history(380)

    def toggle_help(self):
        if not self.history_visible:
            self.toggle_history()
            self.help_visible = False

        self.help_visible = not self.help_visible

        if self.help_visible:
            self.help_frame.pack(
                side="bottom",
                fill="x",
                padx=10,
                pady=(0, 8),
                before=self.history_list
            )
        else:
            self.help_frame.pack_forget()

    def animate_history(self, target_width):
        current_width = self.window.winfo_width()
        difference = target_width - current_width

        if abs(difference) <= 2:
            self.window.geometry(f"{target_width}x560")

            if not self.history_visible:
                self.history_frame.pack_forget()

            self.animating = False
            return

        step = int(difference * 0.2)

        if step == 0:
            step = 1 if difference > 0 else -1

        new_width = current_width + step

        self.window.geometry(f"{new_width}x560")

        self.window.after(
            10,
            lambda: self.animate_history(target_width)
        )

    def evaluate(self, num1, op, num2):
        function = self.operation_functions.get(op)
        if function is None:
            return False, "Error"
        return function(num1, num2)

    def button_click(self, value):

        if value == "C":
            self.expression = ""
            self.just_calculated = False
            self.error_state = False
            self.set_display("0")
            self.expression_var.set("Calculator")
            return

        elif value == "⌫":
            self.expression = self.expression[:-1]
            self.just_calculated = False
            self.error_state = False
            self.set_display(self.expression or "0")
            return
        
        elif value == "=":
            if not self.expression or self.just_calculated:
                return

            success, result = self.evaluate_expression(
                self.expression
            )

            if success:
                formatted = self.format_number(result)

                self.expression_var.set(f"{self.expression} =")
                self.calculation_history.append(
                    f"{self.expression} = {formatted}"
                )

                self.expression = formatted
                self.set_display(formatted)
                self.just_calculated = True
                self.error_state = False
                self.refresh_history()

            else:
                self.set_display(result, error_state_=True)
                self.error_state = True
            
        elif value == "%":
            if self.expression and not self.error_state:
                self.expression += "%"
                self.just_calculated = False
                self.set_display(self.expression)

        else:
            if self.error_state:
                self.expression = ""
                self.error_state = False

            if self.just_calculated:
                if value not in ("+", "-", "×", "÷", "%"):
                    self.expression = ""

                self.just_calculated = False

            self.expression += value
            self.set_display(self.expression)

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()