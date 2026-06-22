class Statistics:
    def __init__(self):
        self.files_scanned=0
        self.files_moved=0
        self.duplicates=0
        self.errors=0
        self.unknown_files=0

    def print_summary(self):

        print("\n" + "=" * 40)
        print("      Smart File Organizer")
        print("=" * 40)
        print(f"Files Scanned : {self.files_scanned}")
        print(f"Files Moved   : {self.files_moved}")
        print(f"Duplicates    : {self.duplicates}")
        print(f"Unknown Files : {self.unknown_files}")
        print(f"Errors        : {self.errors}")
        print("=" * 40)
        print("Organization Complete....")