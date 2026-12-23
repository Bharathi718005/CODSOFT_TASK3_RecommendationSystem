import tkinter as tk
from tkinter import ttk, messagebox
import csv
from pathlib import Path

# Load movie dataset
movies = {}

file_path = Path(__file__).with_name("movies.csv")

with open(file_path, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        movies[row["title"]] = row["genre"].split()

# Colour scheme
BG = "#100C24"
PANEL = "#211A3D"
GOLD = "#FFD166"
PURPLE = "#8B5CF6"
WHITE = "#FFFFFF"
MUTED = "#B9B1D4"
DARK = "#17112D"

# Main window
root = tk.Tk()
root.title("CineMatch | Movie Recommendation System")
root.geometry("760x720")
root.configure(bg=BG)
root.resizable(False, False)

# Centre the window
root.update_idletasks()
x = (root.winfo_screenwidth() - 760) // 2
y = (root.winfo_screenheight() - 720) // 2
root.geometry(f"760x720+{x}+{y}")

# Recommendation function
def recommend():
    selected = movie_var.get()

    if not selected:
        messagebox.showwarning(
            "Selection Required",
            "Please select a movie first!"
        )
        return

    selected_genres = set(movies[selected])
    scores = []

    for title, genres in movies.items():
        if title != selected:
            movie_genres = set(genres)
            common = selected_genres & movie_genres

            if common:
                similarity = (
                    len(common) /
                    len(selected_genres | movie_genres)
                ) * 100

                scores.append((title, similarity))

    scores.sort(key=lambda item: item[1], reverse=True)

    result_box.delete(0, tk.END)

    for title, score in scores[:5]:
        result_box.insert(
            tk.END,
            f"  {title}  |  {score:.0f}% match"
        )

    if not scores:
        result_box.insert(tk.END, "No similar movies found")

    status_label.config(
        text=f"Recommendations for: {selected}"
    )


# Reset function
def reset():
    movie_var.set("")
    result_box.delete(0, tk.END)
    status_label.config(text="Select a movie to begin")


# Header section
header = tk.Frame(root, bg=BG)
header.pack(fill="x", pady=(20, 5))

tk.Label(
    header,
    text="CINEMATCH",
    font=("Georgia", 34, "bold"),
    bg=BG,
    fg=GOLD
).pack()

tk.Label(
    header,
    text="SMART MOVIE RECOMMENDATION SYSTEM",
    font=("Segoe UI", 11, "bold"),
    bg=BG,
    fg=MUTED
).pack(pady=5)

# Decorative line
tk.Frame(
    root,
    bg=PURPLE,
    height=3
).pack(fill="x", padx=35, pady=10)

# Main panel
panel = tk.Frame(root, bg=PANEL)
panel.pack(fill="both", expand=True, padx=35, pady=10)

tk.Label(
    panel,
    text="Choose a Movie",
    font=("Georgia", 19, "bold"),
    bg=PANEL,
    fg=WHITE
).pack(pady=(18, 5))

tk.Label(
    panel,
    text="Discover similar movies based on genre",
    font=("Segoe UI", 11),
    bg=PANEL,
    fg=MUTED
).pack(pady=5)

# Dropdown styling
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Movie.TCombobox",
    font=("Segoe UI", 13),
    fieldbackground=WHITE,
    background=PURPLE,
    foreground=DARK,
    padding=7
)

movie_var = tk.StringVar()

movie_dropdown = ttk.Combobox(
    panel,
    textvariable=movie_var,
    values=sorted(movies.keys()),
    state="readonly",
    style="Movie.TCombobox",
    width=32
)

movie_dropdown.pack(pady=12)

# Recommend button
tk.Button(
    panel,
    text="RECOMMEND MOVIES",
    font=("Segoe UI", 13, "bold"),
    bg=GOLD,
    fg=DARK,
    activebackground="#FFE29A",
    cursor="hand2",
    relief="flat",
    width=25,
    pady=8,
    command=recommend
).pack(pady=8)

# Recommendation heading
tk.Label(
    panel,
    text="Top 5 Similar Movies",
    font=("Georgia", 18, "bold"),
    bg=PANEL,
    fg=GOLD
).pack(pady=(12, 5))

# Results list
result_box = tk.Listbox(
    panel,
    font=("Segoe UI", 12),
    bg=DARK,
    fg=WHITE,
    selectbackground=PURPLE,
    selectforeground=WHITE,
    height=6,
    width=43,
    relief="flat",
    borderwidth=0,
    highlightthickness=1,
    highlightbackground=PURPLE
)

result_box.pack(pady=8)

# Status message
status_label = tk.Label(
    panel,
    text="Select a movie to begin",
    font=("Segoe UI", 10, "italic"),
    bg=PANEL,
    fg=MUTED
)

status_label.pack(pady=4)

# Reset button
tk.Button(
    panel,
    text="Clear Results",
    font=("Segoe UI", 11, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground="#7041D9",
    cursor="hand2",
    relief="flat",
    width=18,
    pady=5,
    command=reset
).pack(pady=(5, 12))

# Footer
tk.Label(
    root,
    text="CODSOFT AI Internship  |  Task 3",
    font=("Segoe UI", 10),
    bg=BG,
    fg=MUTED
).pack(pady=(0, 12))

root.mainloop()