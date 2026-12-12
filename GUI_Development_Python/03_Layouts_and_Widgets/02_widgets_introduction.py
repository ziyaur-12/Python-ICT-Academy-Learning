"""Try common Tkinter widgets in a small form."""

import tkinter as tk
from tkinter import ttk


def main() -> None:
    root = tk.Tk()
    root.title("Introduction to Widgets")
    root.geometry("520x390")
    root.minsize(420, 340)

    content = ttk.Frame(root, padding=24)
    content.pack(fill="both", expand=True)

    ttk.Label(
        content,
        text="Widget sampler",
        font=("Segoe UI", 20, "bold"),
    ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 16))

    ttk.Label(content, text="Your name:").grid(
        row=1, column=0, sticky="w", padx=(0, 12), pady=8
    )
    name_entry = ttk.Entry(content)
    name_entry.grid(row=1, column=1, sticky="ew", pady=8)

    ttk.Label(content, text="Favorite color:").grid(
        row=2, column=0, sticky="w", padx=(0, 12), pady=8
    )
    color_choice = ttk.Combobox(
        content,
        values=("Blue", "Green", "Purple", "Red"),
        state="readonly",
    )
    color_choice.current(0)
    color_choice.grid(row=2, column=1, sticky="ew", pady=8)

    likes_python = tk.BooleanVar(value=False)
    ttk.Checkbutton(
        content,
        text="I enjoy learning Python",
        variable=likes_python,
    ).grid(row=3, column=0, columnspan=2, sticky="w", pady=10)

    result = ttk.Label(content, text="Enter your name and press the button.")
    result.grid(row=5, column=0, columnspan=2, sticky="w", pady=(16, 0))

    def greet() -> None:
        name = name_entry.get().strip() or "Learner"
        color = color_choice.get()
        interest = "and you enjoy Python" if likes_python.get() else ""
        result.config(text=f"Hello, {name}! Your favorite color is {color} {interest}".strip())

    ttk.Button(content, text="Show my choices", command=greet).grid(
        row=4, column=0, columnspan=2, sticky="w", pady=(12, 0)
    )
    content.columnconfigure(1, weight=1)

    root.mainloop()


if __name__ == "__main__":
    main()
