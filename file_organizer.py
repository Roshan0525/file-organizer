from pathlib import Path
import shutil

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".csv", ".pptx"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],
    "Code": [".py", ".cpp", ".c", ".js", ".html", ".css", ".java"],
}

def get_unique_path(dest_file: Path) -> Path:
    """Avoid overwriting existing files by appending a counter (e.g., file_1.pdf)."""
    counter = 1
    new_path = dest_file
    while new_path.exists():
        new_path = dest_file.with_name(f"{dest_file.stem}_{counter}{dest_file.suffix}")
        counter += 1
    return new_path

def organize_folder(target_dir: str, dry_run: bool = True):
    base_path = Path(target_dir).expanduser().resolve()
    if not base_path.exists() or not base_path.is_dir():
        print(f"Error: '{target_dir}' is not a valid directory.")
        return

    moved_count = 0
    for item in base_path.iterdir():
        if item.is_file() and not item.name.startswith("."):
            ext = item.suffix.lower()
            folder_name = next(
                (cat for cat, exts in CATEGORIES.items() if ext in exts),
                "Others"
            )
            dest_dir = base_path / folder_name
            dest_file = get_unique_path(dest_dir / item.name)

            if dry_run:
                print(f"[DRY RUN] {item.name}  -->  {folder_name}/{dest_file.name}")
            else:
                dest_dir.mkdir(exist_ok=True)
                shutil.move(str(item), str(dest_file))
                print(f"[MOVED]   {item.name}  -->  {folder_name}/{dest_file.name}")
            moved_count += 1

    if moved_count == 0:
        print("No files found to organize.")
    else:
        status = "would be organized" if dry_run else "organized"
        print(f"\nDone! {moved_count} file(s) {status}.")

if __name__ == "__main__":
    print("=== Smart File Organizer ===")
    folder = input("Enter folder path (e.g., ~/Downloads): ").strip()
    mode = input("Preview changes first with dry-run? (Y/n): ").strip().lower()
    organize_folder(folder, dry_run=(mode != "n"))
