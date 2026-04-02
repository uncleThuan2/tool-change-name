import tkinter as tk
from tkinter import messagebox


class OrderingWindow:
    def __init__(self, parent, files):
        self.parent = parent
        self.files = files
        self.ordered_files = []
        
        # Create ordering window
        self.window = tk.Toplevel(parent)
        self.window.title("Sắp xếp tên files")
        self.window.geometry("700x500")
        
        # Title
        title_label = tk.Label(
            self.window,
            text="Kéo thả files từ trái sang phải để sắp xếp thứ tự",
            font=("Arial", 12, "bold"),
            pady=10
        )
        title_label.pack()
        
        # Container for listboxes
        container = tk.Frame(self.window)
        container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left side - available files
        left_frame = tk.Frame(container)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        left_label = tk.Label(left_frame, text="Files (chưa sắp xếp)", font=("Arial", 10, "bold"))
        left_label.pack()
        
        self.left_listbox = tk.Listbox(
            left_frame,
            selectmode=tk.SINGLE,
            font=("Arial", 9),
            height=20
        )
        self.left_listbox.pack(fill=tk.BOTH, expand=True)
        
        for file in files:
            self.left_listbox.insert(tk.END, file)
        
        # Middle - buttons
        middle_frame = tk.Frame(container)
        middle_frame.pack(side=tk.LEFT, padx=5)
        
        move_right_btn = tk.Button(
            middle_frame,
            text="→\nThêm",
            command=self.move_right,
            width=5,
            height=2,
            font=("Arial", 9)
        )
        move_right_btn.pack(pady=5)
        
        move_left_btn = tk.Button(
            middle_frame,
            text="←\nXóa",
            command=self.move_left,
            width=5,
            height=2,
            font=("Arial", 9)
        )
        move_left_btn.pack(pady=5)
        
        move_up_btn = tk.Button(
            middle_frame,
            text="↑\nLên",
            command=self.move_up,
            width=5,
            height=2,
            font=("Arial", 9)
        )
        move_up_btn.pack(pady=5)
        
        move_down_btn = tk.Button(
            middle_frame,
            text="↓\nXuống",
            command=self.move_down,
            width=5,
            height=2,
            font=("Arial", 9)
        )
        move_down_btn.pack(pady=5)
        
        # Separator
        tk.Frame(middle_frame, height=1, bg="gray").pack(fill=tk.X, pady=10)
        
        move_all_right_btn = tk.Button(
            middle_frame,
            text=">>\nTất cả",
            command=self.move_all_right,
            width=5,
            height=2,
            font=("Arial", 9),
            bg="#2196F3",
            fg="white"
        )
        move_all_right_btn.pack(pady=5)
        
        move_all_left_btn = tk.Button(
            middle_frame,
            text="<<\nQuay lại",
            command=self.move_all_left,
            width=5,
            height=2,
            font=("Arial", 9),
            bg="#FF9800",
            fg="white"
        )
        move_all_left_btn.pack(pady=5)
        
        # Right side - ordered files
        right_frame = tk.Frame(container)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5)
        
        right_label = tk.Label(right_frame, text="Thứ tự xuất ra", font=("Arial", 10, "bold"))
        right_label.pack()
        
        self.right_listbox = tk.Listbox(
            right_frame,
            selectmode=tk.SINGLE,
            font=("Arial", 9),
            height=20
        )
        self.right_listbox.pack(fill=tk.BOTH, expand=True)
        
        # Bottom buttons
        button_frame = tk.Frame(self.window)
        button_frame.pack(pady=10)
        
        done_btn = tk.Button(
            button_frame,
            text="Hoàn thành & Xuất Excel",
            command=self.on_done,
            font=("Arial", 11, "bold"),
            bg="#4CAF50",
            fg="white",
            padx=20,
            pady=10
        )
        done_btn.pack(side=tk.LEFT, padx=5)
        
        cancel_btn = tk.Button(
            button_frame,
            text="Hủy",
            command=self.window.destroy,
            font=("Arial", 11),
            padx=20,
            pady=10
        )
        cancel_btn.pack(side=tk.LEFT, padx=5)
        
        self.window.transient(parent)
        self.window.grab_set()
    
    def move_right(self):
        selection = self.left_listbox.curselection()
        if selection:
            idx = selection[0]
            item = self.left_listbox.get(idx)
            self.right_listbox.insert(tk.END, item)
            self.left_listbox.delete(idx)
            self.left_listbox.selection_clear(0, tk.END)
    
    def move_left(self):
        selection = self.right_listbox.curselection()
        if selection:
            idx = selection[0]
            item = self.right_listbox.get(idx)
            self.left_listbox.insert(tk.END, item)
            self.right_listbox.delete(idx)
            self.right_listbox.selection_clear(0, tk.END)
    
    def move_up(self):
        selection = self.right_listbox.curselection()
        if selection:
            idx = selection[0]
            if idx > 0:
                item = self.right_listbox.get(idx)
                self.right_listbox.delete(idx)
                self.right_listbox.insert(idx - 1, item)
                self.right_listbox.selection_set(idx - 1)
    
    def move_down(self):
        selection = self.right_listbox.curselection()
        if selection:
            idx = selection[0]
            if idx < self.right_listbox.size() - 1:
                item = self.right_listbox.get(idx)
                self.right_listbox.delete(idx)
                self.right_listbox.insert(idx + 1, item)
                self.right_listbox.selection_set(idx + 1)
    
    def move_all_right(self):
        """Chuyển tất cả items từ trái sang phải"""
        items = [self.left_listbox.get(i) for i in range(self.left_listbox.size())]
        for item in items:
            self.right_listbox.insert(tk.END, item)
        self.left_listbox.delete(0, tk.END)
        self.left_listbox.selection_clear(0, tk.END)
    
    def move_all_left(self):
        """Chuyển tất cả items từ phải lại trái"""
        items = [self.right_listbox.get(i) for i in range(self.right_listbox.size())]
        for item in items:
            self.left_listbox.insert(tk.END, item)
        self.right_listbox.delete(0, tk.END)
        self.right_listbox.selection_clear(0, tk.END)
    
    def on_done(self):
        if self.right_listbox.size() == 0:
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn ít nhất 1 file!")
            return
        
        self.ordered_files = [self.right_listbox.get(i) for i in range(self.right_listbox.size())]
        self.window.destroy()
