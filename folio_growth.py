import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATA = BASE_DIR / "data" / "raw" / "06_industry_folio_count.csv"

OUTPUT = BASE_DIR / "reports" / "charts"
OUTPUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA)

print(df.columns.tolist())

# Detect columns
date_col = None
folio_col = None

for col in df.columns:

    c = col.lower()

    if "date" in c or "month" in c:
        date_col = col

    elif "folio" in c:
        folio_col = col

df[date_col] = pd.to_datetime(df[date_col])

plt.figure(figsize=(12,5))

plt.plot(
    df[date_col],
    df[folio_col],
    linewidth=3
)

plt.scatter(
    df[date_col].iloc[0],
    df[folio_col].iloc[0],
    color="green",
    s=80
)

plt.scatter(
    df[date_col].iloc[-1],
    df[folio_col].iloc[-1],
    color="red",
    s=80
)

plt.title("Industry Folio Growth")
plt.xlabel("Date")
plt.ylabel("Folio Count")

plt.grid(True)

plt.tight_layout()

plt.savefig(
    OUTPUT/"folio_growth.png",
    dpi=300
)

plt.close()

print("Folio Growth Chart Saved Successfully!")