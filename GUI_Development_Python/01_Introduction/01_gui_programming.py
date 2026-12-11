"""Introduce GUI programming with a small interactive Tkinter window."""

import tkinter as tk
from tkinter import messagebox, ttk


def main() -> None:
    root = tk.Tk()
    root.title("Introduction to GUI Programming")
    root.geometry("620x390")
    root.minsize(520, 340)

    content = ttk.Frame(root, padding=24)
    content.pack(fill="both", expand=True)

    ttk.Label(
        content,
        text="Welcome to GUI Programming",
        font=("Segoe UI", 20, "bold"),
    ).pack(anchor="w", pady=(0, 8))

    ttk.Label(
        content,
        text=(
            "A graphical user interface lets people use an application "
            "through windows and visual controls."
        ),
        wraplength=540,
        justify="left",
    ).pack(anchor="w", pady=(0, 20))

    examples = ttk.LabelFrame(content, text="Common GUI parts", padding=14)
    examples.pack(fill="x", pady=(0, 20))

    for row, (name, description) in enumerate(
        (
            ("Window", "The main area that contains the application."),
            ("Widget", "A control such as a label, text box, or button."),
            ("Event", "An action such as clicking a button or pressing a key."),
        )
    ):
        ttk.Label(examples, text=name, font=("Segoe UI", 10, "bold")).grid(
            row=row, column=0, sticky="nw", padx=(0, 12), pady=5
        )
        ttk.Label(examples, text=description, wraplength=420).grid(
            row=row, column=1, sticky="w", pady=5
        )

    def show_message() -> None:
        messagebox.showinfo(
            "GUI event",
            "You clicked a button. The click is an event handled by a function.",
            parent=root,
        )

    ttk.Button(content, text="Try a button event", command=show_message).pack(
        anchor="w"
    )

    root.mainloop()


if __name__ == "__main__":
    main()
