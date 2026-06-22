from logs.logger import log
from utils import get_all_files,create_folder,move_file
from organizer import get_category
from statistics import Statistics
from pathlib import Path
import argparse


parser=argparse.ArgumentParser(description="Smart File Organizer")
parser.add_argument(
    "folder",
    nargs="?",
    help="Folder to Organize"
)
args=parser.parse_args()


log("========== Program Started ==========")
print("smart file organizer")

stats = Statistics()

if args.folder:
    folder = Path(args.folder)

    if not folder.exists() or not folder.is_dir():
        print(" Invalid folder path.")
        exit()

else:
    while True:
        folder = input("📂 Enter the folder path to organize: ").strip()

        if folder == "":
            print("Please enter a folder path.")
            continue

        folder = Path(folder)

        if folder.exists() and folder.is_dir():
            break

        print(" Invalid folder path. Try again.")

files = get_all_files(folder)
for file in files:
    stats.files_scanned += 1

    print(f"Name:{file.name}")

    print(f"Extension:{file.suffix}")

    category=get_category(file.suffix)

    print(f"{file.name} --> {category}")
    if category == "Others":
        stats.unknown_files += 1

    destination_folder=create_folder(folder,category)

    success ,duplicate = move_file(file,destination_folder)

    if success:
        stats.files_moved += 1
        if duplicate:
            stats.duplicates += 1
    else:
        stats.errors+=1

stats.print_summary()
log("========== Program Finished ==========")