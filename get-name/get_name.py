import tkinter as tk
from tkinter import filedialog, messagebox
import os
from openpyxl import Workbook
from datetime import datetime

class FileNameExtractor:
    def __init__(self, root):
        self.root = root
        self.root.title("File Name Extractor Tool")
        self.root.geometry("400x200")
        self.root.resizable(False, False)
        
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
    
    def select_folder(self):
        folder = filedialog.askdirectory(title="Chọn một folder")
        
        if folder:
            self.selected_folder = folder
            self.status_label.config(text=f"Đang xử lý: {folder}")
            self.root.update()
            
            # Get all files
            files = self.get_all_files(folder)
            
            if files:
                # Export to Excel
                output_file = self.export_to_excel(files)
                self.status_label.config(text="✓ Hoàn thành!", fg="green")
                messagebox.showinfo(
                    "Thành công",
                    f"Đã tìm được {len(files)} files\n\nFile Excel: {output_file}"
                )
            else:
                self.status_label.config(text="Không tìm thấy files", fg="red")
                messagebox.showwarning("Kết quả", "Không tìm thấy files trong folder này")
    
    def get_all_files(self, folder):
        """Recursively get all file names in folder"""
        all_files = []
        
        for root, dirs, files in os.walk(folder):
            for file in files:
                # Get relative path from selected folder
                file_path = os.path.join(root, file)
                relative_path = os.path.relpath(file_path, folder)
                all_files.append(relative_path)
        
        # Sort files
        all_files.sort()
        return all_files
    
    def export_to_excel(self, files):
        """Export file names to Excel"""
        wb = Workbook()
        ws = wb.active
        ws.title = "Files"
        
        # Add headers
        ws['A1'] = "Old File Name"
        ws['B1'] = "New File Name"
        
        # Add file names without extension
        for idx, file in enumerate(files, start=2):
            file_without_ext = os.path.splitext(file)[0]
            ws[f'A{idx}'] = file_without_ext
        
        # Auto adjust column A width based on content
        max_length = max([len(str(cell.value)) for cell in ws['A']] + [len("Old File Name")])
        adjusted_width = min(max_length + 2, 80)  # Add padding, max 80
        ws.column_dimensions['A'].width = adjusted_width
        
        # Set column B width
        ws.column_dimensions['B'].width = 50
        
        # Create output filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"files_list_{timestamp}.xlsx"
        
        # Save file in tool directory (current working directory)
        output_path = os.path.join(os.getcwd(), output_file)
        wb.save(output_path)
        
        return output_path

if __name__ == "__main__":
    root = tk.Tk()
    app = FileNameExtractor(root)
    root.mainloop()
