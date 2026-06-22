from config import *

def get_category(extension):
    extension=extension.lower()

    if extension in IMAGE_EXTENSIONS:
        return "Images"
    if extension in DOCUMENT_EXTENSIONS:
        return "Documents"
    if extension in MUSIC_EXTENSIONS:
        return "Music"
    if extension in VIDEO_EXTENSIONS:
        return "Videos"
    if extension in ARCHIVE_EXTENSIONS:
        return "Archives"
    if extension in EXCEL_CSV_EXTENSIONS:
        return "Excel"
    if extension in PYTHON_EXTENSIONS:
        return "Python"
    if extension in EXCECUTABLE_EXTENSIONS:
        return "EXE"
    


    else:
        return "Others"