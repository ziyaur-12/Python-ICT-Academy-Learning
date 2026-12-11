"""Create the first window with Tkinter."""

import tkinter as tk
from tkinter import ttk


def main() -> None:
    root = tk.Tk()
    root.title("My First Tkinter Window")
    root.geometry("480x280")
    root.minsize(360, 220)

    content = ttk.Frame(root, padding=28)
    content.pack(fill="both", expand=True)

    ttk.Label(
        content,
        text="Hello, Tkinter!",
        font=("Segoe UI", 22, "bold"),
    ).pack(pady=(28, 10))
    ttk.Label(
        content,
        text="This is your first Python window.",
        font=("Segoe UI", 11),
    ).pack()
    ttk.Button(content, text="Close window", command=root.destroy).pack(pady=24)

    root.mainloop()


if __name__ == "__main__":
    main()
