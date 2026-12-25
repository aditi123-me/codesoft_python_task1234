import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import json
import os

# ==========================================
# MY TO-DO LIST 2.2 | LAVENDER EDITION
# ==========================================

BG = "#F7F3FC"
WHITE = "#FFFFFF"
PURPLE = "#9275B8"
DARK = "#624A83"
LIGHT = "#E9DFF4"
TEXT = "#393044"
MUTED = "#897E96"

HIGH_BG = "#FCE3E8"
HIGH_FG = "#C45D70"

MED_BG = "#E9DDF7"
MED_FG = "#805BAA"

LOW_BG = "#DFF2E8"
LOW_FG = "#528D70"

FONT = ("Segoe UI", 10)
HEADING_FONT = ("Segoe UI", 19, "bold")

FILE_NAME = "tasks.json"

tasks = []

# ==========================================
# MAIN WINDOW
# ==========================================

root = tk.Tk()
root.title("My To-Do List | Lavender Edition")
root.geometry("950x760")
root.minsize(750, 650)
root.configure(bg=BG)

# ==========================================
# JSON SAVE AND LOAD
# ==========================================

def save_tasks():
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)
    except OSError as error:
        messagebox.showerror("Save Error", str(error))


def load_tasks():
    global tasks

    if not os.path.exists(FILE_NAME):
        tasks = []
        return

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)

        tasks = []

        for item in data:
            # Support older versions that saved tasks as strings
            if isinstance(item, str):
                tasks.append({
                    "title": item,
                    "completed": False,
                    "priority": "Medium",
                    "due_date": ""
                })

            elif isinstance(item, dict):
                tasks.append({
                    "title": item.get("title", "Untitled Task"),
                    "completed": item.get("completed", False),
                    "priority": item.get("priority", "Medium"),
                    "due_date": item.get("due_date", "")
                })

    except (json.JSONDecodeError, OSError):
        messagebox.showerror(
            "Loading Error",
            "Could not load your tasks.json file."
        )
        tasks = []


# ==========================================
# DATE VALIDATION
# ==========================================

def validate_due_date(due, original_due=""):

    if not due:
        return True

    try:
        parsed_date = datetime.strptime(
            due, "%Y-%m-%d"
        ).date()

        # Ensure exact YYYY-MM-DD format
        if parsed_date.strftime("%Y-%m-%d") != due:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Invalid Date",
            "Please enter the date in YYYY-MM-DD format.\n\n"
            "Example: 2026-12-25"
        )
        return False

    # Allow an existing past date to remain unchanged
    if (
        due != original_due
        and parsed_date < datetime.today().date()
    ):
        messagebox.showerror(
            "Past Date Not Allowed",
            "You cannot select a date from the past.\n\n"
            "Please choose today or a future date."
        )
        return False

    return True


def is_overdue(task):

    due = task.get("due_date", "")

    if not due or task.get("completed", False):
        return False

    try:
        due_date = datetime.strptime(
            due, "%Y-%m-%d"
        ).date()

        return due_date < datetime.today().date()

    except ValueError:
        return False


# ==========================================
# PRIORITY COLOURS
# ==========================================

def get_priority_colours(priority):

    if priority == "High":
        return HIGH_BG, HIGH_FG

    elif priority == "Medium":
        return MED_BG, MED_FG

    return LOW_BG, LOW_FG


# ==========================================
# TASK SELECTION
# ==========================================

def get_selected_task():

    selected = pending_list.curselection()

    if selected:
        index = pending_indices[selected[0]]
        return tasks[index]

    selected = completed_list.curselection()

    if selected:
        index = completed_indices[selected[0]]
        return tasks[index]

    return None


def select_pending(event=None):

    completed_list.selection_clear(0, tk.END)


def select_completed(event=None):

    pending_list.selection_clear(0, tk.END)


# ==========================================
# REFRESH TASK DISPLAY
# ==========================================

def refresh_tasks():

    pending_list.delete(0, tk.END)
    completed_list.delete(0, tk.END)

    pending_indices.clear()
    completed_indices.clear()

    search_text = search_entry.get().strip().lower()

    total = len(tasks)
    completed = sum(
        1 for task in tasks if task["completed"]
    )
    pending = total - completed

    # Update dashboard statistics
    total_label.config(text=str(total))
    pending_label.config(text=str(pending))
    completed_label.config(text=str(completed))

    if total > 0:
        progress = (completed / total) * 100
    else:
        progress = 0

    progress_bar["value"] = progress
    progress_text.config(
        text=f"{int(progress)}% completed"
    )

    for index, task in enumerate(tasks):

        title = task["title"]
        priority = task["priority"]
        due = task["due_date"]

        if search_text and search_text not in title.lower():
            continue

        bg, fg = get_priority_colours(priority)

        if task["completed"]:
            display_text = f"  ✓  {title}"

            if due:
                display_text += f"     | Due: {due}"

            display_text += f"     | {priority}"

            completed_list.insert(tk.END, display_text)
            row = completed_list.size() - 1

            completed_list.itemconfig(
                row,
                fg=MUTED,
                bg=BG
            )

            completed_indices.append(index)

        else:
            display_text = f"  •  {title}"

            if due:
                display_text += f"     | Due: {due}"

            display_text += f"     | {priority}"

            if is_overdue(task):
                display_text += "     | OVERDUE"
                bg = HIGH_BG
                fg = HIGH_FG

            pending_list.insert(tk.END, display_text)
            row = pending_list.size() - 1

            pending_list.itemconfig(
                row,
                fg=fg,
                bg=bg
            )

            pending_indices.append(index)


# ==========================================
# ADD TASK
# ==========================================

def add_task():

    title = task_entry.get().strip()
    priority = priority_choice.get()
    due = due_entry.get().strip()

    if not title:
        messagebox.showwarning(
            "Warning",
            "Please enter a task!"
        )
        return

    if not validate_due_date(due):
        return

    tasks.append({
        "title": title,
        "completed": False,
        "priority": priority,
        "due_date": due
    })

    task_entry.delete(0, tk.END)
    due_entry.delete(0, tk.END)

    save_tasks()
    refresh_tasks()

    messagebox.showinfo(
        "Task Added",
        "Your task has been added successfully! 💜"
    )


# ==========================================
# DELETE TASK
# ==========================================

def delete_task():

    task = get_selected_task()

    if task is None:
        messagebox.showwarning(
            "No Selection",
            "Please select a task to delete."
        )
        return

    confirm = messagebox.askyesno(
        "Delete Task",
        f"Are you sure you want to delete:\n\n{task['title']}?"
    )

    if confirm:
        tasks.remove(task)
        save_tasks()
        refresh_tasks()


# ==========================================
# COMPLETE / UNDO TASK
# ==========================================

def complete_task():

    task = get_selected_task()

    if task is None:
        messagebox.showwarning(
            "No Selection",
            "Please select a task first."
        )
        return

    task["completed"] = not task["completed"]

    save_tasks()
    refresh_tasks()


# ==========================================
# EDIT TASK
# ==========================================

def edit_task():

    task = get_selected_task()

    if task is None:
        messagebox.showwarning(
            "No Selection",
            "Please select a task to edit."
        )
        return

    window = tk.Toplevel(root)
    window.title("Edit Task")
    window.geometry("430x390")
    window.configure(bg=BG)
    window.resizable(False, False)
    window.transient(root)
    window.grab_set()

    tk.Label(
        window,
        text="Edit Your Task ✨",
        font=("Segoe UI", 17, "bold"),
        bg=BG,
        fg=DARK
    ).pack(pady=20)

    # Task name
    tk.Label(
        window,
        text="Task Name",
        font=FONT,
        bg=BG,
        fg=TEXT
    ).pack(anchor="w", padx=35)

    name_entry = tk.Entry(
        window,
        font=FONT,
        bg=WHITE,
        fg=TEXT,
        relief="flat",
        highlightthickness=1,
        highlightbackground=LIGHT
    )
    name_entry.pack(fill="x", padx=35, pady=8)
    name_entry.insert(0, task["title"])

    # Priority
    tk.Label(
        window,
        text="Priority",
        font=FONT,
        bg=BG,
        fg=TEXT
    ).pack(anchor="w", padx=35, pady=(10, 0))

    edit_priority = ttk.Combobox(
        window,
        values=["High", "Medium", "Low"],
        state="readonly",
        font=FONT
    )
    edit_priority.pack(fill="x", padx=35, pady=8)
    edit_priority.set(task["priority"])

    # Due date
    tk.Label(
        window,
        text="Due Date (YYYY-MM-DD)",
        font=FONT,
        bg=BG,
        fg=TEXT
    ).pack(anchor="w", padx=35, pady=(10, 0))

    date_entry = tk.Entry(
        window,
        font=FONT,
        bg=WHITE,
        fg=TEXT,
        relief="flat",
        highlightthickness=1,
        highlightbackground=LIGHT
    )
    date_entry.pack(fill="x", padx=35, pady=8)
    date_entry.insert(0, task["due_date"])

    def save_edit():

        name = name_entry.get().strip()
        due = date_entry.get().strip()

        if not name:
            messagebox.showwarning(
                "Warning",
                "Task name cannot be empty!"
            )
            return

        if not validate_due_date(
            due,
            original_due=task["due_date"]
        ):
            return

        task["title"] = name
        task["priority"] = edit_priority.get()
        task["due_date"] = due

        save_tasks()
        refresh_tasks()

        window.destroy()

        messagebox.showinfo(
            "Updated",
            "Your task has been updated successfully! 💜"
        )

    tk.Button(
        window,
        text="Save Changes",
        command=save_edit,
        font=("Segoe UI", 10, "bold"),
        bg=PURPLE,
        fg=WHITE,
        activebackground=DARK,
        activeforeground=WHITE,
        relief="flat",
        cursor="hand2",
        padx=20,
        pady=10
    ).pack(pady=20)


# ==========================================
# BUTTON CREATION
# ==========================================

def create_button(parent, text, command, color=PURPLE):

    return tk.Button(
        parent,
        text=text,
        command=command,
        font=("Segoe UI", 9, "bold"),
        bg=color,
        fg=WHITE,
        activebackground=DARK,
        activeforeground=WHITE,
        relief="flat",
        cursor="hand2",
        padx=15,
        pady=9
    )


# ==========================================
# HEADER
# ==========================================

header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=35, pady=(25, 10))

tk.Label(
    header,
    text="My To-Do List",
    font=HEADING_FONT,
    bg=BG,
    fg=DARK
).pack(anchor="w")

tk.Label(
    header,
    text="Organise your day, one task at a time. 💜",
    font=("Segoe UI", 10),
    bg=BG,
    fg=MUTED
).pack(anchor="w", pady=3)


# ==========================================
# DASHBOARD STATISTICS
# ==========================================

stats_frame = tk.Frame(root, bg=BG)
stats_frame.pack(fill="x", padx=30, pady=15)

def create_stat_card(parent, title, value, color):

    card = tk.Frame(
        parent,
        bg=WHITE,
        padx=15,
        pady=12,
        highlightthickness=1,
        highlightbackground=LIGHT
    )

    card.pack(
        side="left",
        expand=True,
        fill="both",
        padx=6
    )

    tk.Label(
        card,
        text=title,
        font=("Segoe UI", 9),
        bg=WHITE,
        fg=MUTED
    ).pack()

    label = tk.Label(
        card,
        text=value,
        font=("Segoe UI", 20, "bold"),
        bg=WHITE,
        fg=color
    )
    label.pack(pady=3)

    return label


total_label = create_stat_card(
    stats_frame, "TOTAL TASKS", "0", DARK
)

pending_label = create_stat_card(
    stats_frame, "PENDING", "0", HIGH_FG
)

completed_label = create_stat_card(
    stats_frame, "COMPLETED", "0", LOW_FG
)


# ==========================================
# PROGRESS BAR
# ==========================================

progress_frame = tk.Frame(root, bg=BG)
progress_frame.pack(fill="x", padx=38, pady=10)

tk.Label(
    progress_frame,
    text="Your Progress",
    font=("Segoe UI", 10, "bold"),
    bg=BG,
    fg=DARK
).pack(anchor="w")

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Lavender.Horizontal.TProgressbar",
    troughcolor=LIGHT,
    background=PURPLE,
    bordercolor=BG,
    lightcolor=PURPLE,
    darkcolor=PURPLE
)

progress_bar = ttk.Progressbar(
    progress_frame,
    style="Lavender.Horizontal.TProgressbar",
    orient="horizontal",
    mode="determinate",
    maximum=100
)

progress_bar.pack(fill="x", pady=7)

progress_text = tk.Label(
    progress_frame,
    text="0% completed",
    font=("Segoe UI", 9),
    bg=BG,
    fg=MUTED
)
progress_text.pack(anchor="e")


# ==========================================
# ADD TASK SECTION
# ==========================================

add_frame = tk.Frame(
    root,
    bg=WHITE,
    padx=20,
    pady=18,
    highlightthickness=1,
    highlightbackground=LIGHT
)

add_frame.pack(fill="x", padx=35, pady=15)

tk.Label(
    add_frame,
    text="Add a New Task",
    font=("Segoe UI", 12, "bold"),
    bg=WHITE,
    fg=DARK
).pack(anchor="w", pady=(0, 12))

task_entry = tk.Entry(
    add_frame,
    font=FONT,
    bg=BG,
    fg=TEXT,
    relief="flat",
    highlightthickness=1,
    highlightbackground=LIGHT
)

task_entry.pack(fill="x", pady=5, ipady=8)

task_entry.insert(0, "")

# Priority and date row
input_row = tk.Frame(add_frame, bg=WHITE)
input_row.pack(fill="x", pady=8)

tk.Label(
    input_row,
    text="Priority:",
    font=FONT,
    bg=WHITE,
    fg=TEXT
).pack(side="left")

priority_choice = ttk.Combobox(
    input_row,
    values=["High", "Medium", "Low"],
    state="readonly",
    width=12,
    font=FONT
)

priority_choice.pack(side="left", padx=8)
priority_choice.set("Medium")

tk.Label(
    input_row,
    text="Due Date:",
    font=FONT,
    bg=WHITE,
    fg=TEXT
).pack(side="left", padx=(15, 5))

due_entry = tk.Entry(
    input_row,
    font=FONT,
    width=16,
    bg=BG,
    fg=TEXT,
    relief="flat",
    highlightthickness=1,
    highlightbackground=LIGHT
)

due_entry.pack(side="left", ipady=5)

tk.Label(
    add_frame,
    text="Date format: YYYY-MM-DD | Leave blank if there is no deadline.",
    font=("Segoe UI", 8),
    bg=WHITE,
    fg=MUTED
).pack(anchor="w", pady=3)

create_button(
    add_frame,
    "＋ Add Task",
    add_task
).pack(anchor="e", pady=(8, 0))


# ==========================================
# SEARCH SECTION
# ==========================================

search_frame = tk.Frame(root, bg=BG)
search_frame.pack(fill="x", padx=35, pady=(5, 10))

tk.Label(
    search_frame,
    text="Search Tasks",
    font=("Segoe UI", 10, "bold"),
    bg=BG,
    fg=DARK
).pack(anchor="w", pady=5)

search_entry = tk.Entry(
    search_frame,
    font=FONT,
    bg=WHITE,
    fg=TEXT,
    relief="flat",
    highlightthickness=1,
    highlightbackground=LIGHT
)

search_entry.pack(fill="x", ipady=8)

# ==========================================
# ACTION BUTTONS
# ==========================================

button_frame = tk.Frame(root, bg=BG)
button_frame.pack(fill="x", padx=35, pady=10)

create_button(
    button_frame,
    "✎ Edit",
    edit_task,
    DARK
).pack(side="left", padx=(0, 8))

create_button(
    button_frame,
    "✕ Delete",
    delete_task,
    HIGH_FG
).pack(side="left", padx=8)

create_button(
    button_frame,
    "✓ Complete / Undo",
    complete_task,
    LOW_FG
).pack(side="left", padx=8)


# ==========================================
# TASK LISTS
# ==========================================

lists_frame = tk.Frame(root, bg=BG)
lists_frame.pack(
    fill="both",
    expand=True,
    padx=35,
    pady=(5, 20)
)

# Pending tasks
pending_frame = tk.Frame(
    lists_frame,
    bg=WHITE,
    padx=12,
    pady=10,
    highlightthickness=1,
    highlightbackground=LIGHT
)

pending_frame.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(0, 8)
)

tk.Label(
    pending_frame,
    text="Pending Tasks",
    font=("Segoe UI", 11, "bold"),
    bg=WHITE,
    fg=DARK
).pack(anchor="w", pady=(0, 8))

pending_list = tk.Listbox(
    pending_frame,
    font=FONT,
    bg=WHITE,
    fg=TEXT,
    selectbackground=PURPLE,
    selectforeground=WHITE,
    relief="flat",
    borderwidth=0,
    activestyle="none",
    height=10
)

pending_list.pack(fill="both", expand=True)

pending_list.bind(
    "<<ListboxSelect>>",
    select_pending
)


# Completed tasks
completed_frame = tk.Frame(
    lists_frame,
    bg=WHITE,
    padx=12,
    pady=10,
    highlightthickness=1,
    highlightbackground=LIGHT
)

completed_frame.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(8, 0)
)

tk.Label(
    completed_frame,
    text="Completed Tasks",
    font=("Segoe UI", 11, "bold"),
    bg=WHITE,
    fg=DARK
).pack(anchor="w", pady=(0, 8))

completed_list = tk.Listbox(
    completed_frame,
    font=FONT,
    bg=WHITE,
    fg=TEXT,
    selectbackground=PURPLE,
    selectforeground=WHITE,
    relief="flat",
    borderwidth=0,
    activestyle="none",
    height=10
)

completed_list.pack(fill="both", expand=True)

completed_list.bind(
    "<<ListboxSelect>>",
    select_completed
)


# ==========================================
# INDEX TRACKING
# ==========================================

pending_indices = []
completed_indices = []


# ==========================================
# SEARCH EVENT
# ==========================================

search_entry.bind(
    "<KeyRelease>",
    lambda event: refresh_tasks()
)


# ==========================================
# ENTER KEY TO ADD TASK
# ==========================================

task_entry.bind(
    "<Return>",
    lambda event: add_task()
)


# ==========================================
# START APPLICATION
# ==========================================

load_tasks()
refresh_tasks()

root.mainloop()