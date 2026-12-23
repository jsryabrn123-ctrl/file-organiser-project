
from pathlib import Path
import shutil

# File categories
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Audio": [".mp3", ".wav"],
    "Code": [".py", ".js", ".html", ".css"]
}


def organize_files(folder_path, dry_run=False):
    folder = Path(folder_path)

    # Check whether folder exists
    if not folder.exists() or not folder.is_dir():
        print("Invalid folder path!")
        return

    for file in folder.iterdir():

        # Ignore folders
        if file.is_dir():
            continue

        # Find category
        category = "Others"

        for name, extensions in CATEGORIES.items():
            if file.suffix.lower() in extensions:
                category = name
                break

        # Create destination folder
        destination_folder = folder / category
        destination_file = destination_folder / file.name

        # Avoid overwriting existing files
        if destination_file.exists():
            print(f"Skipped: {file.name} (already exists)")
            continue

        if dry_run:
            print(f"[PREVIEW] {file.name} -> {category}/")
        else:
            destination_folder.mkdir(exist_ok=True)
            shutil.move(str(file), str(destination_file))
            print(f"Moved: {file.name} -> {category}/")

    if dry_run:
        print("\nPreview complete. No files were moved.")
    else:
        print("\nFile organization complete!")


def main():
    print("=== Python File Organizer ===")

    folder_path = input("Enter folder path: ")

    choice = input("Preview changes first? (yes/no): ").lower()

    if choice == "yes":
        organize_files(folder_path, dry_run=True)
    else:
        organize_files(folder_path)


if __name__ == "__main__":
    main()
