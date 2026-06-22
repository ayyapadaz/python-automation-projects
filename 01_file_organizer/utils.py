from pathlib import Path
from logs.logger import log
import shutil
from duplicate_handler import get_unique_filename

def get_all_files(folder_path):
    folder=Path(folder_path)

    files=[]
    for item in folder.iterdir():
        if item.is_file():
            files.append(item)
    return files

def create_folder(parent_folder, folder_name):
    folder = Path(parent_folder) / folder_name

    folder.mkdir(exist_ok=True)
    log(f"Created folder: {folder_name}")

    return folder

def move_file(file_path,destination_folder):
    try:
        destination = Path(destination_folder) / file_path.name
        original_destination =destination

        destination = get_unique_filename(destination)
        duplicate = destination != original_destination
        shutil.move(file_path, destination)
        log(f"Moved {file_path.name} -> {destination.name}")
        return True, duplicate
    
    except Exception as e:
        log(f"ERROR moving {file_path.name}: {e}")

        return False, False

    