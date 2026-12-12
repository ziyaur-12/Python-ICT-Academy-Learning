"""Arrange a simple contact form with Tkinter's grid geometry manager."""

import tkinter as tk
from tkinter import ttk


def main() -> None:
    root = tk.Tk()
    root.title("Grid Layout Form")
    root.geometry("540x340")
    root.minsize(420, 300)

    content = ttk.Frame(root, padding=24)
    content.pack(fill="both", expand=True)

    ttk.Label(
        content,
        text="Contact form",
        font=("Segoe UI", 20, "bold"),
    ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 18))

    name_entry = ttk.Entry(content)
    email_entry = ttk.Entry(content)
    message_entry = ttk.Entry(content)

    for row, (label, entry) in enumerate(
        (
            ("Name", name_entry),
            ("Email", email_entry),
            ("Message", message_entry),
        ),
        start=1,
    ):
        ttk.Label(content, text=f"{label}:").grid(
            row=row, column=0, sticky="w", padx=(0, 14), pady=8
        )
        entry.grid(row=row, column=1, sticky="ew", pady=8)

    status = tk.StringVar(value="Fill in the fields, then select Submit.")
    ttk.Label(content, textvariable=status, wraplength=460).grid(
        row=5, column=0, columnspan=2, sticky="w", pady=(16, 8)
    )

    def submit() -> None:
        name = name_entry.get().strip()
        email = email_entry.get().strip()
        if not name or not email:
            status.set("Please enter at least your name and email.")
            return
        status.set(f"Thanks, {name}. Your form is ready.")

    ttk.Button(content, text="Submit", command=submit).grid(
        row=4, column=1, sticky="e", pady=(12, 0)
    )
    content.columnconfigure(1, weight=1)

    root.mainloop()


if __name__ == "__main__":
    main()
