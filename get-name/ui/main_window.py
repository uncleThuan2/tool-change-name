import tkinter as tk
from tkinter import filedialog, messagebox
from .ordering_window import OrderingWindow
from services.file_service import FileService


class FileNameExtractor:
    def __init__(self, root):
        self.root = root
        self.root.title("File Name Extractor Tool")
        self.root.geometry("400x200")
        self.root.resizable(False, False)
        
        self.file_service = FileService()
        
        # Title
        title_label = tk.Label(
            root, 
            text="File Name Extractor", 
            font=("Arial", 16, "bold"),
            pady=20
        )
        title_label.pack()
        
        # Description
        desc_label = tk.Label(
            root,
            text="Chọn một folder để lấy tên files\nVà xuất ra file Excel",
            font=("Arial", 10),
            justify=tk.CENTER
        )
        desc_label.pack(pady=10)
        
        # Button to select folder
        self.select_btn = tk.Button(
            root,
            text="Chọn Folder",
            command=self.select_folder,
            font=("Arial", 12),
            bg="#4CAF50",
            fg="white",
            padx=10,
            pady=10,
            width=20,
            height=2
        )
        self.select_btn.pack(pady=20)
        
        # Status label
        self.status_label = tk.Label(
            root,
            text="Chờ đợi...",
            font=("Arial", 9),
            fg="gray"
        )
        self.status_label.pack(pady=10)
        
        self.selected_folder = None
        self.ordering_window = None
    
    def select_folder(self):
        folder = filedialog.askdirectory(title="Chọn một folder")
        
        if folder:
            self.selected_folder = folder
            self.status_label.config(text=f"Đang xử lý: {folder}")
            self.root.update()
            
            # Get all files
            files = self.file_service.get_all_files(folder)
            
            if files:
                # Open ordering window
                self.ordering_window = OrderingWindow(self.root, files)
                self.root.wait_window(self.ordering_window.window)
                
                # After ordering, export to Excel
                if self.ordering_window.ordered_files:
                    output_file = self.file_service.export_to_excel(self.ordering_window.ordered_files)
                    self.status_label.config(text="✓ Hoàn thành!", fg="green")
                    messagebox.showinfo(
                        "Thành công",
                        f"Đã xuất {len(self.ordering_window.ordered_files)} files\n\nFile Excel: {output_file}"
                    )
            else:
                self.status_label.config(text="Không tìm thấy files", fg="red")
                messagebox.showwarning("Kết quả", "Không tìm thấy files trong folder này")
