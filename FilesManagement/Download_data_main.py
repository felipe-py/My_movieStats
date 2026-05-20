import time

from get_letterboxd_data import get_letterboxd_data
from Remove_files import extract_files, delete_unnecessary_files, delete_directory


get_letterboxd_data()

time.sleep(5)

extract_files()

time.sleep(5)

delete_unnecessary_files()
delete_directory()
