import pandas as pd
import os

raw_folder = "data/raw"
processed_folder = "data/processed"

for file in os.listdir(raw_folder):
    if file.endswith(".csv"):

        raw_df = pd.read_csv(
            os.path.join(raw_folder, file)
        )

        clean_file = file.replace(
            ".csv",
            "_clean.csv"
        )

        processed_df = pd.read_csv(
            os.path.join(
                processed_folder,
                clean_file
            )
        )

        print(
            file,
            "| Raw:",
            len(raw_df),
            "| Clean:",
            len(processed_df)
        )