# GUI Development in Python

A beginner-friendly set of Tkinter lessons, starting with a simple window and ending with a small interactive Task Planner app.

## Project structure

```text
GUI_Development_Python/
├── README.md
├── 01_Introduction/
│   ├── 01_gui_programming.py
│   └── 02_pycharm_setup.md
├── 02_Tkinter_Basics/
│   ├── 01_first_window.py
│   └── 02_titles_and_icons.py
├── 03_Layouts_and_Widgets/
│   ├── 01_layouts_introduction.py
│   ├── 02_widgets_introduction.py
│   └── 03_grid_layout.py
└── 04_GUI_Integration/
    └── 01_ui_events_functions_layouts.py
```

## Lessons

- `01_Introduction/01_gui_programming.py` — a small GUI overview and a button event.
- `01_Introduction/02_pycharm_setup.md` — how to open and run these lessons in PyCharm.
- `02_Tkinter_Basics/01_first_window.py` — create and run a first Tkinter window.
- `02_Tkinter_Basics/02_titles_and_icons.py` — set a window title and draw a simple icon using Tkinter.
- `03_Layouts_and_Widgets/01_layouts_introduction.py` — arrange widgets with frames and `pack`.
- `03_Layouts_and_Widgets/02_widgets_introduction.py` — use labels, an entry, a combobox, a checkbox, and a button.
- `03_Layouts_and_Widgets/03_grid_layout.py` — arrange a form using the `grid` layout manager.
- `04_GUI_Integration/01_ui_events_functions_layouts.py` — combine widgets, layout, and event handlers in a Task Planner.

## Requirements

- Python 3
- Tkinter, which is included with the standard Python installation on most Windows installers

No third-party packages are required. To check Tkinter, run:

```powershell
python -m tkinter
```

This should open a small Tkinter test window.

## Run a lesson

Open PowerShell or the terminal in your editor, go to this folder, and run a lesson. For example, to launch the completed Task Planner:

```powershell
cd "D:\code\Python ICT Academy\GUI_Development_Python"
python .\04_GUI_Integration\01_ui_events_functions_layouts.py
```

To run a different lesson, replace the script path with the file you want to open. You can also open a `.py` file in PyCharm and select **Run**.

## What the Task Planner looks like

The final lesson opens a window titled **Task Planner**. It has a heading, a text box for a new task, an **Add task** button, a scrollable task list, and buttons to mark a selected task as done or delete it. Pressing **Enter** in the text box also adds the task. The status line at the bottom displays helpful feedback.
