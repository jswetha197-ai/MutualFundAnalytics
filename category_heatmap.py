import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path

# -----------------------------
# Project Paths
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "data" / "raw" / "05_category_inflows.csv"

OUTPUT_DIR = BASE_DIR / "reports" / "charts"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# -----------------------------
# Load Data
# -----------------------------
df = pd.read_csv(DATA_FILE)

print(df.columns.tolist())

# -----------------------------
# Detect columns automatically
# -----------------------------
month_col = None
category_col = None
value_col = None

for col in df.columns:
    c = col.lower()

    if "month" in c or "date" in c:
        month_col = col

    elif "category" in c:
        category_col = col

    elif "inflow" in c or "amount" in c or "net" in c:
        value_col = col

# -----------------------------
# Pivot Table
# -----------------------------
pivot = df.pivot_table(
    index=category_col,
    columns=month_col,
    values=value_col,
    aggfunc="sum"
)

# -----------------------------
# Plot Heatmap
# -----------------------------
plt.figure(figsize=(14,6))

sns.heatmap(
    pivot,
    cmap="YlGnBu",
    annot=True,
    fmt=".0f"
)

plt.title("Category Inflow Heatmap")
plt.xlabel("Month")
plt.ylabel("Category")

plt.tight_layout()

# -----------------------------
# Save
# -----------------------------
output_file = OUTPUT_DIR / "category_heatmap.png"

plt.savefig(output_file, dpi=300)

plt.show()

print("Category Heatmap Saved Successfully!")