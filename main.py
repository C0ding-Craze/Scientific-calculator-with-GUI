import tkinter as tk
from tkinter import messagebox
import math
import ast
import operator

# Safe math operations mapping
allowed_operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg
}

def rgb_to_hex(rgb_tuple):
    """Convert an RGB tuple (R, G, B) to a hex string."""
    return "#{:02x}{:02x}{:02x}".format(*rgb_tuple)

def safe_eval(expr):
    """Safely evaluate a mathematical expression using AST."""
    def _eval(node):
        if isinstance(node, ast.Num):  # numbers
            return node.n
        elif isinstance(node, ast.BinOp):
            if type(node.op) not in allowed_operators:
                raise ValueError("Unsupported operator")
            return allowed_operators[type(node.op)](_eval(node.left), _eval(node.right))
        elif isinstance(node, ast.UnaryOp):
            if type(node.op) not in allowed_operators:
                raise ValueError("Unsupported unary operator")
            return allowed_operators[type(node.op)](_eval(node.operand))
        else:
            raise ValueError("Invalid expression")
    
    node = ast.parse(expr, mode='eval').body
    return _eval(node)

class ScientificCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.root.geometry("400x500")
        self.root.resizable(False, False)

        # 🎨 Colors as RGB tuples (background, foreground)
        self.COLORS = {
            "bg": ((46, 46, 46), (255, 255, 255)),
            "button": ((60, 63, 65), (255, 255, 255)),
            "entry": ((30, 30, 30), (255, 255, 255)),
            "clear": ((255, 85, 85), (255, 255, 255)),
            "active_btn": ((78, 78, 78), (255, 255, 255)),
            "active_clear": ((255, 119, 119), (255, 255, 255))
        }

        # Apply background color
        self.root.configure(bg=rgb_to_hex(self.COLORS["bg"][0]))

        # Entry widget
        self.entry = tk.Entry(
            root, font=("Arial", 20), justify="right", bd=10, relief=tk.RIDGE,
            bg=rgb_to_hex(self.COLORS["entry"][0]), fg=rgb_to_hex(self.COLORS["entry"][1])
        )
        self.entry.grid(row=0, column=0, columnspan=5, pady=10, padx=10, sticky="nsew")

        # Buttons layout
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3), ('C', 1, 4),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3), ('√', 2, 4),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3), ('^', 3, 4),
            ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3), ('π', 4, 4),
            ('sin', 5, 0), ('cos', 5, 1), ('tan', 5, 2), ('log', 5, 3), ('ln', 5, 4)
        ]

        for (text, row, col) in buttons:
            if text == 'C':
                button = tk.Button(
                    root, text=text, font=("Arial", 15),
                    command=lambda t=text: self.on_button_click(t),
                    bg=rgb_to_hex(self.COLORS["clear"][0]), fg=rgb_to_hex(self.COLORS["clear"][1]),
                    activebackground=rgb_to_hex(self.COLORS["active_clear"][0]),
                    activeforeground=rgb_to_hex(self.COLORS["active_clear"][1])
                )
            else:
                button = tk.Button(
                    root, text=text, font=("Arial", 15),
                    command=lambda t=text: self.on_button_click(t),
                    bg=rgb_to_hex(self.COLORS["button"][0]), fg=rgb_to_hex(self.COLORS["button"][1]),
                    activebackground=rgb_to_hex(self.COLORS["active_btn"][0]),
                    activeforeground=rgb_to_hex(self.COLORS["active_btn"][1])
                )
            button.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

        for i in range(6):
            self.root.grid_rowconfigure(i, weight=1)
        for j in range(5):
            self.root.grid_columnconfigure(j, weight=1)

    def on_button_click(self, text):
        try:
            if text == '=':
                expression = self.entry.get().replace('^', '**')
                result = safe_eval(expression)
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(result))
            elif text == 'C':
                self.entry.delete(0, tk.END)
            elif text == '√':
                value = float(self.entry.get())
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(math.sqrt(value)))
            elif text == 'π':
                self.entry.insert(tk.END, str(math.pi))
            elif text in ('sin', 'cos', 'tan'):
                value = math.radians(float(self.entry.get()))
                if text == 'sin':
                    result = math.sin(value)
                elif text == 'cos':
                    result = math.cos(value)
                else:
                    result = math.tan(value)
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(result))
            elif text == 'log':
                value = float(self.entry.get())
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(math.log10(value)))
            elif text == 'ln':
                value = float(self.entry.get())
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(math.log(value)))
            else:
                self.entry.insert(tk.END, text)
        except Exception as e:
            messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    calc = ScientificCalculator(root)
    root.mainloop()
