import pandas as pd
import os

raw_folder = "data/raw"
processed_folder = "data/processed"

os.makedirs(processed_folder, exist_ok=True)

for file in os.listdir(raw_folder):
    if file.endswith(".csv"):
        path = os.path.join(raw_folder, file)

        df = pd.read_csv(path)

        # Remove duplicates
        df = df.drop_duplicates()

        # Remove fully empty rows
        df = df.dropna(how="all")

        output = os.path.join(
            processed_folder,
            file.replace(".csv", "_clean.csv")
        )

        df.to_csv(output, index=False)

        print(f"Saved: {output}")