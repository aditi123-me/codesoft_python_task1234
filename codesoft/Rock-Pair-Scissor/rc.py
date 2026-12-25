import tkinter as tk
from tkinter import messagebox
import random

# ==========================================
# COLOURS - LAVENDER THEME
# ==========================================

BG = "#F7F3FC"
PURPLE = "#9275B8"
DARK = "#624A83"
LIGHT = "#E9DFF4"
WHITE = "#FFFFFF"
TEXT = "#453653"
GREEN = "#65A982"
RED = "#D97979"

# ==========================================
# GAME VARIABLES
# ==========================================

user_score = 0
computer_score = 0

choices = ["Rock", "Paper", "Scissors"]

# ==========================================
# GAME LOGIC
# ==========================================

def play_game(user_choice):

    global user_score, computer_score

    computer_choice = random.choice(choices)

    # Display choices
    user_label.config(text=f"You chose: {user_choice}")
    computer_label.config(text=f"Computer chose: {computer_choice}")

    # Determine winner
    if user_choice == computer_choice:
        result_label.config(
            text="It's a TIE!",
            fg=PURPLE
        )

    elif (
        (user_choice == "Rock" and computer_choice == "Scissors") or
        (user_choice == "Scissors" and computer_choice == "Paper") or
        (user_choice == "Paper" and computer_choice == "Rock")
    ):
        result_label.config(
            text="YOU WIN!",
            fg=GREEN
        )
        user_score += 1

    else:
        result_label.config(
            text="COMPUTER WINS!",
            fg=RED
        )
        computer_score += 1

    # Update score
    score_label.config(
        text=f"Your Score: {user_score}     Computer Score: {computer_score}"
    )

# ==========================================
# RESET GAME
# ==========================================

def reset_game():

    global user_score, computer_score

    user_score = 0
    computer_score = 0

    user_label.config(text="You chose: -")
    computer_label.config(text="Computer chose: -")
    result_label.config(text="Make your move!", fg=DARK)

    score_label.config(
        text="Your Score: 0     Computer Score: 0"
    )

# ==========================================
# MAIN WINDOW
# ==========================================

root = tk.Tk()

root.title("Rock Paper Scissors Game")
root.geometry("550x600")
root.configure(bg=BG)
root.resizable(False, False)

# ==========================================
# TITLE
# ==========================================

title = tk.Label(
    root,
    text="ROCK PAPER SCISSORS",
    font=("Arial", 23, "bold"),
    bg=BG,
    fg=DARK
)
title.pack(pady=25)

subtitle = tk.Label(
    root,
    text="Choose your move and challenge the computer!",
    font=("Arial", 11),
    bg=BG,
    fg=TEXT
)
subtitle.pack(pady=5)

# ==========================================
# CHOICE BUTTONS
# ==========================================

button_frame = tk.Frame(root, bg=BG)
button_frame.pack(pady=30)

def create_button(name):
    return tk.Button(
        button_frame,
        text=name,
        font=("Arial", 13, "bold"),
        bg=LIGHT,
        fg=DARK,
        activebackground=PURPLE,
        activeforeground=WHITE,
        width=12,
        height=2,
        relief="flat",
        cursor="hand2",
        command=lambda: play_game(name)
    )

rock_button = create_button("Rock")
rock_button.grid(row=0, column=0, padx=7)

paper_button = create_button("Paper")
paper_button.grid(row=0, column=1, padx=7)

scissors_button = create_button("Scissors")
scissors_button.grid(row=0, column=2, padx=7)

# ==========================================
# GAME RESULTS
# ==========================================

result_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=25,
    pady=20
)
result_frame.pack(pady=15, fill="x", padx=35)

user_label = tk.Label(
    result_frame,
    text="You chose: -",
    font=("Arial", 13),
    bg=WHITE,
    fg=TEXT
)
user_label.pack(pady=8)

computer_label = tk.Label(
    result_frame,
    text="Computer chose: -",
    font=("Arial", 13),
    bg=WHITE,
    fg=TEXT
)
computer_label.pack(pady=8)

result_label = tk.Label(
    result_frame,
    text="Make your move!",
    font=("Arial", 20, "bold"),
    bg=WHITE,
    fg=DARK
)
result_label.pack(pady=15)

# ==========================================
# SCOREBOARD
# ==========================================

score_label = tk.Label(
    root,
    text="Your Score: 0     Computer Score: 0",
    font=("Arial", 13, "bold"),
    bg=BG,
    fg=DARK
)
score_label.pack(pady=20)

# ==========================================
# PLAY AGAIN BUTTON
# ==========================================

reset_button = tk.Button(
    root,
    text="PLAY AGAIN / RESET",
    font=("Arial", 12, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground=DARK,
    activeforeground=WHITE,
    width=22,
    height=2,
    relief="flat",
    cursor="hand2",
    command=reset_game
)
reset_button.pack(pady=10)

# ==========================================
# EXIT BUTTON
# ==========================================

exit_button = tk.Button(
    root,
    text="EXIT GAME",
    font=("Arial", 10),
    bg=BG,
    fg=RED,
    relief="flat",
    cursor="hand2",
    command=root.destroy
)
exit_button.pack(pady=5)

# ==========================================
# RUN APPLICATION
# ==========================================

root.mainloop()