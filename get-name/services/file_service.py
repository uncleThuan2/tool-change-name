import os
from openpyxl import Workbook
from datetime import datetime


class FileService:
    """Service để quản lý các thao tác file"""
    
    @staticmethod
    def get_all_files(folder):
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
    
    @staticmethod
    def export_to_excel(files):
        """Export file names to Excel"""
        wb = Workbook()
        ws = wb.active
        ws.title = "Files"
        
        # Add headers
        ws['A1'] = "Old File Name"
        ws['B1'] = "New File Name"
        
        # Add file names without extension in the ordered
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
