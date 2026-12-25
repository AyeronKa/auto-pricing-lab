from pathlib import Path
from sklearn.datasets import fetch_openml #Where the ML data actually gets fetched (uv installed scikit learn for me)
import pandas as pd

#STEP 1: FIND THE DATA FOLDER (Resolve, cd, then go into specific folder)
this_file = Path(__file__).resolve(); #Turn this file into C:path
project_folder = this_file.parents[2] #Go up 3 folders (0,1,2)
DATA = project_folder/"data" #"Go into data"

#STEP 2: List the tables, with their ID numbers on openml.org
SOURCES = {
    "freq": 41214, #Policies, and how many claims each one had
    "sev": 41215, #How much each claim costed
}

#STEP 3: A function that gives you one table
def load(name):
    """Give back the table called "freq" or "sev"."""
    file = DATA / f"{name}.parquet"  # for example: data/freq.parquet

    if not file.exists():
        print("Downloading", name)
        DATA.mkdir(exist_ok = True) #Make the data folder if needed

        dataset_id = SOURCES[name] 
        download = fetch_openml(data_id = dataset_id, as_frame = True) #I want a pandas table
        table = download.frame #I just want the frame, not the table
        table.to_parquet(file) #Save it

    return pd.read_parquet(file)

#Where the code actually starts
if __name__ == "__main__":
    for name in SOURCES: #"freq", then "sev"
        table = load(name)
        print(name, table.shape)