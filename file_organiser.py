from pathlib import Path
import shutil

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp"},
    "Documents": {".pdf", ".docx", ".doc", ".txt", ".xlsx", ".xls", ".pptx", ".ppt"},
    "Videos": {".mp4", ".mov", ".avi", ".mkv", ".webm"},
    "Audio": {".mp3", ".wav", ".flac", ".m4a", ".ogg"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
}

def organise_files():
    print("\n--- FILE ORGANISER ---")
    folder = Path(input("Folder to organise: ").strip().strip('"')).expanduser()
    if not folder.is_dir():
        print("Folder not found.")
        return
    plan = []
    for item in folder.iterdir():
        if item.is_file():
            category = next((name for name, exts in CATEGORIES.items()
                             if item.suffix.lower() in exts), "Other")
            destination = folder / category / item.name
            if not destination.exists():
                plan.append((item, destination))
    if not plan:
        print("No files need organising.")
        return
    print(f"\nPreview: {len(plan)} file(s) will be moved.")
    for source, destination in plan[:20]:
        print(f"  {source.name} -> {destination.parent.name}/")
    if input("\nType YES to confirm: ").strip() != "YES":
        print("Cancelled. Nothing moved.")
        return
    moved = 0
    for source, destination in plan:
        destination.parent.mkdir(exist_ok=True)
        if not destination.exists():
            shutil.move(str(source), str(destination))
            moved += 1
    print(f"Finished. Moved {moved} file(s).")
