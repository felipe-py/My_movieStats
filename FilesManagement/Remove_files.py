import zipfile
import shutil
from datetime import date
import os
from pathlib import Path

exported_directory = Path("Data/LetterboxdData")
unzip_data = Path("Data/LetterboxdData/exported_data")

def extract_files():
    print("Extracting files")

    zip_path = f"Data/LetterboxdData/letterboxd_data_{date.today()}.zip"
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(exported_directory / "exported_data")
    os.remove(zip_path)
    print("Extracted successfully")

def delete_unnecessary_files():
    print("Deleting unnecessary files")
    files = ["watched.csv", "comments.csv", "ratings.csv", "reviews.csv", "profile.csv"]

    for i in range(len(files)):
        file_path = unzip_data / files[i]
        if file_path.exists():
            os.remove(file_path)
            print(f"{file_path} deleted successfully")
        else:
            print(f"{file_path} does not found")

def delete_directory():
    print("Deleting directories")
    packages = ["deleted", "likes", "lists", "orphaned"]

    for i in range(len(packages)):
        path = unzip_data / packages[i]
        if os.path.isfile(path) or os.path.islink(path):
            # remove file
            os.remove(path)
        elif os.path.isdir(path):
            # remove directory and all its content
            shutil.rmtree(path)
        else:
            print("Path {} is not a file or dir.".format(path))
