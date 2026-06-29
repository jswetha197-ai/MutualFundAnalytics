import pandas as pd
import os

folder = "data/raw"

for file in os.listdir(folder):
    if file.endswith(".csv"):
        print("\n" + "=" * 50)
        print(file)
        print(pd.read_csv(os.path.join(folder, file)).columns.tolist())