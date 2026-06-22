import pandas as pd
import os

dataset_folder = "data/raw"

for file in os.listdir(dataset_folder):
    if file.endswith(".csv"):
        path = os.path.join(dataset_folder, file)

        df = pd.read_csv(path)

        print("\n" + "="*50)
        print("Dataset:", file)
        print("="*50)

        print("\nShape:")
        print(df.shape)

        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())