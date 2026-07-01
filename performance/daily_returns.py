from pathlib import Path
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =====================================================
# PROJECT PATHS
# =====================================================

CURRENT_FILE = Path(__file__).resolve()

PROJECT_ROOT = CURRENT_FILE.parent.parent

RAW_DATA = PROJECT_ROOT / "data" / "raw"
PROCESSED = PROJECT_ROOT / "data" / "processed"
CHARTS = PROJECT_ROOT / "reports" / "charts"

PROCESSED.mkdir(parents=True, exist_ok=True)
CHARTS.mkdir(parents=True, exist_ok=True)

# =====================================================
# LOAD DATA
# =====================================================

csv_file = RAW_DATA / "02_nav_history.csv"

if not csv_file.exists():
    raise FileNotFoundError(f"\nDataset not found:\n{csv_file}")

df = pd.read_csv(csv_file)

print("\nColumns Found:")
print(df.columns.tolist())

# =====================================================
# DETECT REQUIRED COLUMNS
# =====================================================

date_col = None
nav_col = None
scheme_col = None

for c in df.columns:
    name = c.lower()

    if "date" in name:
        date_col = c

    if "nav" in name:
        nav_col = c

    if "amfi" in name or "scheme" in name:
        scheme_col = c

if date_col is None:
    raise Exception("Date column not found")

if nav_col is None:
    raise Exception("NAV column not found")

if scheme_col is None:
    raise Exception("Scheme column not found")

print("\nDetected Columns")
print("Date   :", date_col)
print("NAV    :", nav_col)
print("Scheme :", scheme_col)

# =====================================================
# CLEAN DATA
# =====================================================

df[date_col] = pd.to_datetime(df[date_col])

df = df.sort_values([scheme_col, date_col])

df[nav_col] = pd.to_numeric(df[nav_col], errors="coerce")

# =====================================================
# DAILY RETURNS
# =====================================================

df["daily_return"] = (
    df.groupby(scheme_col)[nav_col]
      .pct_change()
)

# =====================================================
# SAVE CSV
# =====================================================

output_csv = PROCESSED / "daily_returns.csv"

df.to_csv(output_csv, index=False)

print("\nSaved:")
print(output_csv)

# =====================================================
# DISTRIBUTION PLOT
# =====================================================

plt.figure(figsize=(10,6))

sns.histplot(
    df["daily_return"].dropna(),
    bins=60,
    kde=True,
    color="royalblue"
)

plt.title("Distribution of Daily Returns")

plt.xlabel("Daily Return")

plt.ylabel("Frequency")

plt.grid(alpha=0.3)

plt.tight_layout()

chart = CHARTS / "daily_returns_distribution.png"

plt.savefig(chart, dpi=300)

plt.close()

print("\nChart Saved:")
print(chart)

# =====================================================
# SUMMARY
# =====================================================

print("\nDaily Return Statistics\n")

print(df["daily_return"].describe())

print("\nDaily Returns Analysis Completed Successfully!")