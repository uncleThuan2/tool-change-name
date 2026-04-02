import tkinter as tk
from ui.main_window import FileNameExtractor


if __name__ == "__main__":
    root = tk.Tk()
    app = FileNameExtractor(root)
    root.mainloop()
