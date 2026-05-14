# File Organizer

A simple and intuitive desktop application built with Python and `customtkinter` that helps you organize your messy folders by automatically categorizing files into subfolders based on their file extensions.

## Features

- **Graphical User Interface:** Easy-to-use GUI built with modern CustomTkinter.
- **Automated Categorization:** Automatically sorts files into predefined categories like Images, Documents, PDFs, Archives, Videos, Music, Code, etc.
- **Duplicate Handling:** Prevents overwriting files with the same name by automatically appending a counter to the filename.
- **Activity Log:** Displays real-time logging of the organization process directly in the app.
- **Multithreading:** The organization process runs in the background, keeping the UI responsive.

## How it Works

When you run the application, you can select a target directory. Upon clicking the "Organize Files" button, the script scans all the files in the chosen directory. It checks the extension of each file against a predefined dictionary of categories. 

For example:
- `.jpg`, `.png`, `.gif` -> `Images` folder
- `.pdf` -> `PDFs` folder
- `.mp4`, `.mkv` -> `Videos` folder
- `.py`, `.js`, `.html` -> `Code` folder

If a folder for a specific category doesn't exist, it will be created automatically. The files are then moved into their respective folders.

## How to Use

1. Ensure you have Python installed along with the required libraries (like `customtkinter`).
2. Run the script:
   ```bash
   python "file Organizer.py"
   ```
3. The File Organizer window will appear.
4. Click the **Browse** button or type the path of the directory you want to organize.
5. Click the **Organize Files** button.
6. The application will sort the files and display the progress and summary in the log window below.

---

<p align="center">
  <b>powered By Robyetul Islam</b>
</p>
