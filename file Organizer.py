import os
import shutil
from pathlib import Path
import threading
import customtkinter as ctk
from tkinter import filedialog

# File extensions and their categories
file_extensions = {
    'pdf': 'PDFs',
    'png': 'Images',
    'jpg': 'Images',
    'jpeg': 'Images',
    'gif': 'Images',
    'bmp': 'Images',
    'svg': 'Images',
    'webp': 'Images',
    'doc': 'Documents',
    'docx': 'Documents',
    'txt': 'Documents',
    'rtf': 'Documents',
    'odt': 'Documents',
    'csv': 'Data',
    'xlsx': 'Data',
    'xls': 'Data',
    'json': 'Data',
    'xml': 'Data',
    'zip': 'Archives',
    'rar': 'Archives',
    '7z': 'Archives',
    'tar': 'Archives',
    'gz': 'Archives',
    'exe': 'Executables',
    'msi': 'Executables',
    'mp3': 'Music',
    'wav': 'Music',
    'flac': 'Music',
    'aac': 'Music',
    'ogg': 'Music',
    'mp4': 'Videos',
    'avi': 'Videos',
    'flv': 'Videos',
    'wmv': 'Videos',
    'mov': 'Videos',
    'mkv': 'Videos',
    'webm': 'Videos',
    'py': 'Code',
    'js': 'Code',
    'html': 'Code',
    'css': 'Code',
    'cpp': 'Code',
    'java': 'Code',
    'c': 'Code',
    'php': 'Code',
}

class FileOrganizerApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("File Organizer")
        self.geometry("600x450")
        self.minsize(500, 400)

        ctk.set_appearance_mode("System")
        ctk.set_default_color_theme("blue")

        # Configure grid layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        # Title Label
        self.title_label = ctk.CTkLabel(self, text="File Organizer", font=ctk.CTkFont(size=24, weight="bold"))
        self.title_label.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="w")

        # Directory Selection Frame
        self.dir_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.dir_frame.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        self.dir_frame.grid_columnconfigure(0, weight=1)

        self.dir_entry = ctk.CTkEntry(self.dir_frame, placeholder_text="Select directory to organize...")
        self.dir_entry.grid(row=0, column=0, padx=(0, 10), pady=0, sticky="ew")
        
        # default directory to user's Downloads folder
        default_dir = str(Path.home() / "Downloads")
        self.dir_entry.insert(0, default_dir)

        self.browse_btn = ctk.CTkButton(self.dir_frame, text="Browse", width=100, command=self.browse_directory)
        self.browse_btn.grid(row=0, column=1, padx=0, pady=0)

        # Log Textbox
        self.log_textbox = ctk.CTkTextbox(self, state="disabled", font=ctk.CTkFont(family="Consolas", size=12))
        self.log_textbox.grid(row=2, column=0, padx=20, pady=10, sticky="nsew")

        # Action Frame
        self.action_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.action_frame.grid(row=3, column=0, padx=20, pady=(10, 20), sticky="ew")
        self.action_frame.grid_columnconfigure(0, weight=1)

        self.organize_btn = ctk.CTkButton(self.action_frame, text="Organize Files", font=ctk.CTkFont(weight="bold"), height=40, command=self.start_organizing)
        self.organize_btn.grid(row=0, column=0, padx=0, pady=0, sticky="ew")

    def log(self, message):
        self.log_textbox.configure(state="normal")
        self.log_textbox.insert("end", message + "\n")
        self.log_textbox.see("end")
        self.log_textbox.configure(state="disabled")

    def browse_directory(self):
        initial_dir = self.dir_entry.get().strip().strip('"').strip("'")
        if not initial_dir or not os.path.exists(initial_dir):
            initial_dir = str(Path.home())
            
        selected_dir = filedialog.askdirectory(initialdir=initial_dir)
        if selected_dir:
            self.dir_entry.delete(0, "end")
            self.dir_entry.insert(0, selected_dir)

    def start_organizing(self):
        directory = self.dir_entry.get().strip().strip('"').strip("'")
        if not directory:
            self.log("Error: No directory specified.")
            return

        if not os.path.exists(directory):
            self.log(f"Error: Directory '{directory}' does not exist!")
            return

        self.organize_btn.configure(state="disabled")
        self.log_textbox.configure(state="normal")
        self.log_textbox.delete("1.0", "end")
        self.log_textbox.configure(state="disabled")
        
        # Run organizing in a separate thread to keep UI responsive
        threading.Thread(target=self.organize_files, args=(directory,), daemon=True).start()

    def organize_files(self, directory):
        self.log(f"Starting organization in: {directory}...")
        
        try:
            items = os.listdir(directory)
            files = [item for item in items if os.path.isfile(os.path.join(directory, item))]
            
            if not files:
                self.log("No files found to organize in the directory.")
                self.organize_btn.configure(state="normal")
                return
                
            self.log(f"Found {len(files)} files to organize.\n" + "-"*40)
            
            organized_count = 0
            skipped_count = 0
            
            for filename in files:
                file_path = os.path.join(directory, filename)
                file_extension = Path(filename).suffix.lower().lstrip('.')
                
                if not file_extension:
                    self.log(f"Skipping '{filename}' (no file extension)")
                    skipped_count += 1
                    continue
                    
                category = file_extensions.get(file_extension, 'Other')
                category_path = os.path.join(directory, category)
                
                if not os.path.exists(category_path):
                    os.makedirs(category_path)
                    self.log(f"Created folder: {category}")
                    
                dest_path = os.path.join(category_path, filename)
                
                counter = 1
                while os.path.exists(dest_path):
                    name_parts = Path(filename).stem
                    ext = Path(filename).suffix
                    new_name = f"{name_parts}_{counter}{ext}"
                    dest_path = os.path.join(category_path, new_name)
                    counter += 1
                    
                try:
                    shutil.move(file_path, dest_path)
                    self.log(f"Moved: {filename} -> {category}/{os.path.basename(dest_path)}")
                    organized_count += 1
                except Exception as e:
                    self.log(f"Error moving {filename}: {e}")
                    skipped_count += 1
                    
            self.log("\n" + "="*40)
            self.log("ORGANIZATION COMPLETE!")
            self.log(f"Total files organized: {organized_count}")
            self.log(f"Files skipped: {skipped_count}")
            self.log("="*40)
            
        except Exception as e:
            self.log(f"Critical error: {e}")
            
        finally:
            self.organize_btn.configure(state="normal")

def main():
    app = FileOrganizerApp()
    app.mainloop()

if __name__ == "__main__":
    main()