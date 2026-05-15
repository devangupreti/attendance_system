# app/utils_ui.py
import tkinter as tk
from tkinter import simpledialog

def ask_name_popup():
    """Shows a simple Tkinter popup to ask for a student's name."""
    root = tk.Tk()
    root.withdraw()  # hide main window
    name = simpledialog.askstring("Register Face", "Enter Student's Name:")
    root.destroy()
    return name
