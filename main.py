import tkinter as tk
from gui import FileIntegrityMonitor

def main():
    root = tk.Tk()
    app = FileIntegrityMonitor(root)
    root.mainloop()

if __name__ == "__main__":
    main()