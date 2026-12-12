"""Introduce Tkinter layouts with frames and the pack geometry manager."""

import tkinter as tk
from tkinter import ttk


def main() -> None:
    root = tk.Tk()
    root.title("Introduction to Layouts")
    root.geometry("620x390")
    root.minsize(500, 320)

    page = ttk.Frame(root, padding=24)
    page.pack(fill="both", expand=True)

    ttk.Label(
        page,
        text="Layouts arrange widgets",
        font=("Segoe UI", 20, "bold"),
    ).pack(anchor="w", pady=(0, 8))
    ttk.Label(
        page,
        text=(
            "A Frame groups related widgets. Here, pack places the header "
            "above two side-by-side panels."
        ),
        wraplength=540,
        justify="left",
    ).pack(anchor="w", pady=(0, 20))

    panels = ttk.Frame(page)
    panels.pack(fill="both", expand=True)

    for title, description in (
        ("Left panel", "This is one frame."),
        ("Right panel", "This is another frame."),
    ):
        panel = ttk.LabelFrame(panels, text=title, padding=16)
        panel.pack(side="left", fill="both", expand=True, padx=6)
        ttk.Label(panel, text=description, wraplength=180).pack(anchor="nw")

    ttk.Label(
        page,
        text="Resize the window to see the panels expand.",
    ).pack(anchor="w", pady=(16, 0))

    root.mainloop()


if __name__ == "__main__":
    main()
