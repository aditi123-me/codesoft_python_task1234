import tkinter as tk
from tkinter import messagebox
import string
import secrets

# ==============================
# COLOURS - LAVENDER THEME
# ==============================

BG = "#F7F3FC"
WHITE = "#FFFFFF"
PURPLE = "#9275B8"
DARK = "#624A83"
LIGHT = "#E9DFF4"
TEXT = "#352B40"
GREEN = "#72A88A"
RED = "#D97777"

# ==============================
# MAIN WINDOW
# ==============================

root = tk.Tk()
root.title("Password Generator")
root.geometry("520x780")
root.configure(bg=BG)
root.resizable(False, False)

# ==============================
# VARIABLES
# ==============================

length_var = tk.IntVar(value=12)
upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
number_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)

# ==============================
# FUNCTIONS
# ==============================

def generate_password():

    try:
        length = length_var.get()

        if length < 1 or length > 128:
            messagebox.showwarning(
                "Invalid Length",
                "Choose a length between 1 and 128."
            )
            return

    except tk.TclError:
        messagebox.showwarning(
            "Invalid Input",
            "Please enter a valid password length."
        )
        return

    characters = ""
    selected = []

    if upper_var.get():
        selected.append(string.ascii_uppercase)

    if lower_var.get():
        selected.append(string.ascii_lowercase)

    if number_var.get():
        selected.append(string.digits)

    if symbol_var.get():
        selected.append(string.punctuation)

    if not selected:
        messagebox.showwarning(
            "No Selection",
            "Please select at least one character type."
        )
        return

    if length < len(selected):
        messagebox.showwarning(
            "Password Too Short",
            "Increase password length to match "
            "the number of selected character types."
        )
        return

    # Generate at least one character from each category
    password_list = [
        secrets.choice(group) for group in selected
    ]

    characters = "".join(selected)

    # Fill remaining password length
    for i in range(length - len(password_list)):
        password_list.append(secrets.choice(characters))

    # Shuffle password characters securely
    secrets.SystemRandom().shuffle(password_list)

    password = "".join(password_list)

    password_entry.config(state="normal")
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)
    password_entry.config(state="readonly")

    check_strength(length, len(set(selected)))


def check_strength(length, categories):

    if length >= 16 and categories >= 3:
        strength_label.config(
            text="Strong Password",
            fg=GREEN
        )

    elif length >= 10 and categories >= 2:
        strength_label.config(
            text="Moderate Password",
            fg=PURPLE
        )

    else:
        strength_label.config(
            text="Weak Password",
            fg=RED
        )


def copy_password():

    password = password_entry.get()

    if not password:
        messagebox.showinfo(
            "No Password",
            "Generate a password first!"
        )
        return

    root.clipboard_clear()
    root.clipboard_append(password)
    root.update()

    messagebox.showinfo(
        "Copied!",
        "Password copied to clipboard."
    )


def clear_password():

    password_entry.config(state="normal")
    password_entry.delete(0, tk.END)
    password_entry.config(state="readonly")

    strength_label.config(
        text="Not generated yet",
        fg=TEXT
    )


# ==============================
# HEADER
# ==============================

header = tk.Frame(root, bg=PURPLE, height=115)
header.pack(fill="x")

tk.Label(
    header,
    text="🔐",
    font=("Arial", 28),
    bg=PURPLE
).pack(pady=(12, 0))

tk.Label(
    header,
    text="PASSWORD GENERATOR",
    font=("Arial", 20, "bold"),
    fg=WHITE,
    bg=PURPLE
).pack()

tk.Label(
    header,
    text="Create strong and secure passwords",
    font=("Arial", 10),
    fg=WHITE,
    bg=PURPLE
).pack(pady=5)

# ==============================
# MAIN CONTENT
# ==============================

main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True, padx=35, pady=10)

# PASSWORD LENGTH

tk.Label(
    main,
    text="Password Length",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=TEXT
).pack(anchor="w")

length_frame = tk.Frame(main, bg=BG)
length_frame.pack(fill="x", pady=8)

tk.Spinbox(
    length_frame,
    from_=1,
    to=128,
    textvariable=length_var,
    font=("Arial", 12),
    width=10,
    justify="center",
    bg=WHITE,
    fg=DARK,
    buttonbackground=LIGHT,
    relief="flat"
).pack(anchor="w")

# CHARACTER OPTIONS

tk.Label(
    main,
    text="Password Requirements",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=TEXT
).pack(anchor="w", pady=(15, 8))

options = [
    ("Uppercase Letters (A-Z)", upper_var),
    ("Lowercase Letters (a-z)", lower_var),
    ("Numbers (0-9)", number_var),
    ("Special Characters (@#$%)", symbol_var)
]

for label, variable in options:

    tk.Checkbutton(
        main,
        text=label,
        variable=variable,
        font=("Arial", 10),
        bg=BG,
        fg=TEXT,
        activebackground=BG,
        selectcolor=WHITE,
        anchor="w"
    ).pack(fill="x", pady=3)

# GENERATE BUTTON

tk.Button(
    main,
    text="✦  GENERATE PASSWORD",
    command=generate_password,
    font=("Arial", 12, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground=DARK,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    pady=12
).pack(fill="x", pady=(20, 15))

# PASSWORD DISPLAY

tk.Label(
    main,
    text="Your Generated Password",
    font=("Arial", 11, "bold"),
    bg=BG,
    fg=TEXT
).pack(anchor="w")

password_entry = tk.Entry(
    main,
    font=("Arial", 14, "bold"),
    justify="center",
    bg=WHITE,
    fg=DARK,
    relief="flat",
    readonlybackground=WHITE,
    state="readonly"
)

password_entry.pack(fill="x", ipady=12, pady=8)

# PASSWORD STRENGTH

strength_label = tk.Label(
    main,
    text="Not generated yet",
    font=("Arial", 10, "bold"),
    bg=BG,
    fg=TEXT
)

strength_label.pack(pady=5)

# BUTTONS

button_frame = tk.Frame(main, bg=BG)
button_frame.pack(fill="x", pady=12)

tk.Button(
    button_frame,
    text="📋 Copy Password",
    command=copy_password,
    font=("Arial", 10, "bold"),
    bg=LIGHT,
    fg=DARK,
    activebackground=PURPLE,
    relief="flat",
    cursor="hand2",
    pady=10
).pack(side="left", fill="x", expand=True, padx=(0, 5))

tk.Button(
    button_frame,
    text="✖ Clear",
    command=clear_password,
    font=("Arial", 10, "bold"),
    bg="#F2E2E2",
    fg="#9B5555",
    activebackground=RED,
    relief="flat",
    cursor="hand2",
    pady=10
).pack(side="right", fill="x", expand=True, padx=(5, 0))

# ==============================
# FOOTER
# ==============================

tk.Label(
    root,
    text="Made with Python ♡",
    font=("Arial", 9),
    bg=BG,
    fg=PURPLE
).pack(pady=8)

# ==============================
# RUN APPLICATION
# ==============================

root.mainloop()