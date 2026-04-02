import tkinter as tk
from tkinter import filedialog, messagebox
import os
import openpyxl
from pathlib import Path


class FileRenamerTool:
    def __init__(self, root):
        self.root = root
        self.root.title("File Renamer Tool")
        self.root.geometry("400x250")
        self.root.resizable(False, False)
        
        self.folder_path = tk.StringVar()
        self.excel_path = tk.StringVar()
        
        # Main frame
        main_frame = tk.Frame(root, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title = tk.Label(main_frame, text="File Renamer", font=("Arial", 16, "bold"))
        title.pack(pady=(0, 20))
        
        # Folder selection
        folder_frame = tk.Frame(main_frame)
        folder_frame.pack(fill=tk.X, pady=10)
        tk.Label(folder_frame, text="Folder:", width=10, anchor="e").pack(side=tk.LEFT, padx=(0, 5))
        tk.Label(folder_frame, textvariable=self.folder_path, bg="white", relief=tk.SUNKEN, 
                 height=1).pack(side=tk.LEFT, fill=tk.X, expand=True)
        tk.Button(folder_frame, text="Browse", command=self.select_folder, width=8).pack(side=tk.LEFT, padx=(5, 0))
        
        # Excel file selection
        excel_frame = tk.Frame(main_frame)
        excel_frame.pack(fill=tk.X, pady=10)
        tk.Label(excel_frame, text="Excel file:", width=10, anchor="e").pack(side=tk.LEFT, padx=(0, 5))
        tk.Label(excel_frame, textvariable=self.excel_path, bg="white", relief=tk.SUNKEN, 
                 height=1).pack(side=tk.LEFT, fill=tk.X, expand=True)
        tk.Button(excel_frame, text="Browse", command=self.select_excel, width=8).pack(side=tk.LEFT, padx=(5, 0))
        
        # Button frame
        button_frame = tk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(20, 0))
        tk.Button(button_frame, text="Rename Files", command=self.rename_files, 
                  bg="#4CAF50", fg="white", height=2).pack(fill=tk.X, pady=5)
        tk.Button(button_frame, text="Exit", command=root.quit, 
                  bg="#f44336", fg="white", height=1).pack(fill=tk.X)
    
    def select_folder(self):
        folder = filedialog.askdirectory(title="Select Folder")
        if folder:
            self.folder_path.set(folder)
    
    def select_excel(self):
        excel_file = filedialog.askopenfilename(
            title="Select Excel File",
            filetypes=[("Excel files", "*.xlsx *.xls"), ("All files", "*.*")]
        )
        if excel_file:
            self.excel_path.set(excel_file)
    
    def rename_files(self):
        folder = self.folder_path.get()
        excel_file = self.excel_path.get()
        
        # Validation
        if not folder or not os.path.isdir(folder):
            messagebox.showerror("Error", "Please select a valid folder")
            return
        
        if not excel_file or not os.path.isfile(excel_file):
            messagebox.showerror("Error", "Please select a valid Excel file")
            return
        
        try:
            # Read Excel file
            wb = openpyxl.load_workbook(excel_file)
            ws = wb.active
            
            # Get all files in folder
            files_in_folder = {f.lower(): f for f in os.listdir(folder) 
                             if os.path.isfile(os.path.join(folder, f))}
            
            renamed_count = 0
            skipped_count = 0
            errors = []
            order_number = 0  # Counter for sequential numbering
            
            # Process each row in Excel (skip header - start from row 2)
            for row_idx, row in enumerate(ws.iter_rows(min_row=2, values_only=True), 2):
                # Skip completely empty rows
                if not row or (not row[0] and not row[1]):
                    continue
                
                # Safely convert to string
                try:
                    old_name = str(row[0]).strip() if row[0] else ""
                    new_name = str(row[1]).strip() if row[1] else ""
                except:
                    continue
                
                # Skip if old_name is empty
                if not old_name:
                    continue
                
                # Skip if new_name is empty (means: don't rename this file)
                if not new_name:
                    skipped_count += 1
                    continue
                
                # Find matching file: check if old_name matches with or without extension
                old_name_lower = old_name.lower()
                actual_old_name = None
                
                # First: try exact match (including extension)
                if old_name_lower in files_in_folder:
                    actual_old_name = files_in_folder[old_name_lower]
                else:
                    # Second: try matching without extension (old_name is name without ext)
                    # Find file that starts with old_name (case-insensitive)
                    for file_key, file_name in files_in_folder.items():
                        # Split both by dot to compare base names
                        file_base = file_key.rsplit('.', 1)[0]  # Get name without extension
                        if file_base == old_name_lower:
                            actual_old_name = file_name
                            break
                
                # If no file found, skip
                if not actual_old_name:
                    skipped_count += 1
                    continue
                
                # Get file extension from actual file
                file_ext = ""
                if "." in actual_old_name:
                    file_ext = "." + actual_old_name.rsplit(".", 1)[1]
                
                # Increment order number for sequential naming
                order_number += 1
                
                # Prepare new filename with order number and extension
                new_filename_with_ext = f"{order_number}. {new_name}{file_ext}"
                
                # Rename file
                try:
                    old_path = os.path.join(folder, actual_old_name)
                    new_path = os.path.join(folder, new_filename_with_ext)
                    
                    # Check if new file path already exists
                    if os.path.exists(new_path):
                        errors.append(f"Row {row_idx}: '{new_filename_with_ext}' already exists")
                        order_number -= 1  # Revert counter on error
                        continue
                    
                    os.rename(old_path, new_path)
                    renamed_count += 1
                    
                except Exception as e:
                    errors.append(f"Row {row_idx}: {str(e)}")
                    order_number -= 1  # Revert counter on error
            
            # Show results
            result_msg = f"✓ Đã đổi tên: {renamed_count} file\n✓ Bỏ qua: {skipped_count} file"
            
            if errors:
                result_msg += f"\n\n⚠️ Lỗi ({len(errors)}):\n" + "\n".join(errors[:5])
                if len(errors) > 5:
                    result_msg += f"\n... và {len(errors) - 5} lỗi khác"
                messagebox.showwarning("Hoàn thành", result_msg)
            else:
                messagebox.showinfo("Hoàn thành", result_msg)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to read Excel file: {str(e)}")


def main():
    root = tk.Tk()
    app = FileRenamerTool(root)
    root.mainloop()


if __name__ == "__main__":
    main()
