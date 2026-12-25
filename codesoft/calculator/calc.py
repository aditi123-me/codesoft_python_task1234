import tkinter as tk

# ==========================================
# LAVENDER CALCULATOR
# ==========================================

BG = "#F7F3FC"
DISPLAY_BG = "#FFFFFF"
PURPLE = "#9275B8"
DARK = "#624A83"
LIGHT = "#E9DFF4"
TEXT = "#382B48"
OPERATOR = "#D8C6EA"
EQUAL = "#8060A8"

root = tk.Tk()
root.title("Lavender Calculator")
root.geometry("350x510")
root.resizable(False, False)
root.configure(bg=BG)

expression = ""

# ==========================================
# DISPLAY
# ==========================================

display_var = tk.StringVar(value="0")

display = tk.Entry(
    root,
    textvariable=display_var,
    font=("Arial", 30, "bold"),
    bg=DISPLAY_BG,
    fg=TEXT,
    bd=0,
    justify="right",
    state="readonly",
    readonlybackground=DISPLAY_BG
)

display.pack(fill="x", padx=18, pady=(25, 20), ipady=20)

# ==========================================
# CALCULATOR FUNCTIONS
# ==========================================

def update_display():
    display_var.set(expression if expression else "0")


def press(value):
    global expression

    if value == "C":
        expression = ""

    elif value == "⌫":
        expression = expression[:-1]

    elif value == "=":
        calculate()
        return

    elif value == "%":
        try:
            if expression:
                result = eval(expression, {"__builtins__": {}}, {})
                expression = str(result / 100)
        except:
            expression = "Error"

    else:
        if expression == "Error":
            expression = ""

        if value in "+-*/":
            if expression and expression[-1] in "+-*/":
                expression = expression[:-1] + value
            elif expression:
                expression += value
        elif value == ".":
            current = expression.replace("+", " ").replace("-", " ")
            current = current.replace("*", " ").replace("/", " ")
            last_number = current.split()[-1] if current.split() else ""

            if "." not in last_number:
                if not last_number:
                    expression += "0"
                expression += "."
        else:
            expression += value

    update_display()


def calculate():
    global expression

    try:
        if not expression:
            return

        if expression[-1] in "+-*/.":
            return

        result = eval(expression, {"__builtins__": {}}, {})

        if isinstance(result, float):
            if result.is_integer():
                result = int(result)

        expression = str(result)
        update_display()

    except ZeroDivisionError:
        expression = "Cannot divide by zero"
        update_display()

    except:
        expression = "Error"
        update_display()


# ==========================================
# BUTTON FRAME
# ==========================================

button_frame = tk.Frame(root, bg=BG)
button_frame.pack(expand=True, fill="both", padx=15, pady=10)

buttons = [
    ["C", "⌫", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "=", ""]
]

# ==========================================
# CREATE BUTTONS
# ==========================================

for row_index, row in enumerate(buttons):

    button_frame.grid_rowconfigure(row_index, weight=1)

    for col_index, value in enumerate(row):

        button_frame.grid_columnconfigure(col_index, weight=1)

        if value == "":
            continue

        if value == "=":
            bg_color = EQUAL
            fg_color = "white"
        elif value in ["+", "-", "*", "/"]:
            bg_color = OPERATOR
            fg_color = DARK
        elif value in ["C", "⌫", "%"]:
            bg_color = LIGHT
            fg_color = DARK
        else:
            bg_color = DISPLAY_BG
            fg_color = TEXT

        btn = tk.Button(
            button_frame,
            text=value,
            font=("Arial", 18, "bold"),
            bg=bg_color,
            fg=fg_color,
            activebackground=PURPLE,
            activeforeground="white",
            bd=0,
            relief="flat",
            cursor="hand2",
            command=lambda v=value: press(v)
        )

        btn.grid(
            row=row_index,
            column=col_index,
            padx=5,
            pady=5,
            sticky="nsew"
        )

# ==========================================
# KEYBOARD SUPPORT
# ==========================================

def keyboard_input(event):

    key = event.char

    if key in "0123456789.+-*/":
        press(key)

    elif event.keysym == "Return":
        calculate()

    elif event.keysym == "BackSpace":
        press("⌫")

    elif event.keysym == "Escape":
        press("C")


root.bind("<Key>", keyboard_input)

# ==========================================
# RUN APPLICATION
# ==========================================

root.mainloop()