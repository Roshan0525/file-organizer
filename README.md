# Smart File Organizer

A lightweight Python command-line utility that automatically sorts cluttered directories (like `Downloads` or `Desktop`) into categorized subfolders based on file extensions.

## Features
- **Automatic Categorization:** Sorts files into `Images`, `Documents`, `Videos`, `Audio`, `Archives`, `Code`, and `Others`.
- **Safe Dry-Run Mode:** Preview where files will move before making any actual changes on disk.
- **Collision Protection:** Automatically renames duplicate filenames (e.g., `notes_1.pdf`) so existing files are never overwritten.
- **Zero External Dependencies:** Built purely with Python's standard library (`pathlib` and `shutil`).

## How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com
   cd smart-file-organizer
   ```
2. Run the script (requires Python 3.7+):
   ```bash
   python organizer.py
   ```
3. Enter the target folder path (e.g., `~/Downloads`) and choose whether to run a dry-run preview first.

## Example Output
```text
=== Smart File Organizer ===
Enter folder path (e.g., ~/Downloads): ~/Downloads
Preview changes first with dry-run? (Y/n): y
[DRY RUN] resume.pdf  -->  Documents/resume.pdf
[DRY RUN] photo.jpg   -->  Images/photo.jpg
[DRY RUN] setup.zip   -->  Archives/setup.zip

Done! 3 file(s) would be organized.
```
