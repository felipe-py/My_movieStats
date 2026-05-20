import subprocess
from pathlib import Path
import pandas as pd

from df_stats_utils import NEW_count_topics, count_topics

#letterboxd_data = Path("Data/LetterboxdData/exported_data/diary.csv")
updated_letterboxd_data = Path("Data/newer_diary.csv")
n_df = pd.read_csv(updated_letterboxd_data)

#subprocess.run(["python", "FilesManagement/Download_data_main.py"])

print(count_topics("Genre", n_df))
print("--------------------------------------------------")
print(NEW_count_topics("Genre", n_df))

