import os
from datetime import datetime


class FileValidator:
    def __init__(self, directory):
        self.directory = directory

    def list_files(self):
        if not os.path.exists(self.directory):
            print("Directory does not exist.")
            return

        files = os.listdir(self.directory)

        if not files:
            print("No files found in directory.")
            return

        for file in files:
            file_path = os.path.join(self.directory, file)
            size = os.path.getsize(file_path)
            modified_time = datetime.fromtimestamp(
                os.path.getmtime(file_path)
            )

            print(f"File: {file}")
            print(f"Size: {size} bytes")
            print(f"Last Modified: {modified_time}")
            print("-" * 40)


if __name__ == "__main__":
    directory_path = input("Enter directory path to validate: ")
    validator = FileValidator(directory_path)
    validator.list_files()
