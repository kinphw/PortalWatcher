import tkinter as tk
from gui_app import PortalWatcherApp
import sys
import subprocess

def check_playwright_install():
    """
    Optional: Check if playwright browsers are installed.
    For this prototype, we assume the user ran the install command.
    """
    pass

def main():
    root = tk.Tk()
    app = PortalWatcherApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_close)
    root.mainloop()

if __name__ == "__main__":
    main()
