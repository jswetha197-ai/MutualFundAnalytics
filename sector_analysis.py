import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATA = BASE_DIR / "data" / "raw" / "09_portfolio_holdings.csv"

OUTPUT = BASE_DIR / "reports" / "charts"
OUTPUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA)

print(df.columns.tolist())

sector_col = None
weight_col = None

for col in df.columns:

    c = col.lower()

    if "sector" in c:
        sector_col = col

    elif "weight" in c:
        weight_col = col

sector = df.groupby(sector_col)[weight_col].sum()

plt.figure(figsize=(8,8))

plt.pie(
    sector,
    labels=sector.index,
    autopct="%1.1f%%",
    wedgeprops={"width":0.4}
)

plt.title("Sector Allocation")

plt.savefig(
    OUTPUT / "sector_allocation.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Sector Allocation Chart Saved Successfully!")