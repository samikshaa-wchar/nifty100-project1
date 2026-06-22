import pandas as pd
import os

data_path = "data/raw"

for file in os.listdir(data_path):
    if file.endswith(".xlsx"):
        file_path = os.path.join(data_path, file)

        df = pd.read_excel(file_path)

        print("=" * 50)
        print("Loaded:", file)
        print("Rows:", len(df))
        print("Columns:", len(df.columns))