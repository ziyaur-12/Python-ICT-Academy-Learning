"""Set a Tkinter window title and create a small in-memory icon."""

import tkinter as tk
from tkinter import ttk


def create_icon(root: tk.Tk) -> tk.PhotoImage:
    icon = tk.PhotoImage(master=root, width=16, height=16)
    for y in range(16):
        for x in range(16):
            if 2 <= x <= 13 and 2 <= y <= 13:
                color = "#2563eb"
                if 5 <= x <= 10 and 5 <= y <= 10:
                    color = "#ffffff"
                icon.put(color, (x, y))
    return icon


def main() -> None:
    root = tk.Tk()
    root.title("Window Titles and Icons")
    root.geometry("500x300")
    root.minsize(380, 240)

    icon = create_icon(root)
    root.iconphoto(True, icon)

    content = ttk.Frame(root, padding=28)
    content.pack(fill="both", expand=True)

    ttk.Label(
        content,
        text="Window title and icon",
        font=("Segoe UI", 20, "bold"),
    ).pack(pady=(24, 10))
    ttk.Label(
        content,
        text=(
            "The title appears in the title bar. The blue-and-white icon "
            "is created in Python, so no image file is needed."
        ),
        wraplength=400,
        justify="center",
    ).pack()

    root.mainloop()


if __name__ == "__main__":
    main()
