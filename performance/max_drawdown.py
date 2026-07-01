from pathlib import Path
import os
import pandas as pd
import numpy as np

# ============================================
# Project Paths
# ============================================

BASE_DIR = Path(__file__).resolve().parent.parent

NAV_FILE = BASE_DIR / "data" / "processed" / "02_nav_history_clean.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "max_drawdown.csv"

os.makedirs(BASE_DIR / "data" / "processed", exist_ok=True)

# ============================================
# Load NAV History
# ============================================

df = pd.read_csv(NAV_FILE)

print("Columns Found:")
print(df.columns.tolist())

# ============================================
# Convert Data Types
# ============================================

df["date"] = pd.to_datetime(df["date"])
df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

df = df.sort_values(["amfi_code", "date"])

# ============================================
# Maximum Drawdown
# ============================================

results = []

for fund, grp in df.groupby("amfi_code"):

    grp = grp.sort_values("date").copy()

    grp["running_max"] = grp["nav"].cummax()

    grp["drawdown"] = (grp["nav"] / grp["running_max"]) - 1

    max_dd = grp["drawdown"].min()

    worst = grp.loc[grp["drawdown"].idxmin()]

    scheme = ""

    if "scheme_name" in grp.columns:
        scheme = grp["scheme_name"].iloc[0]

    results.append({
        "amfi_code": fund,
        "scheme_name": scheme,
        "max_drawdown_pct": round(max_dd * 100, 2),
        "worst_date": worst["date"]
    })

result = pd.DataFrame(results)

result["Drawdown_Rank"] = result["max_drawdown_pct"].rank(
    ascending=False,
    method="dense"
)

result.to_csv(
    OUTPUT_FILE,
    index=False
)

print("\nTop 10 Lowest Drawdowns\n")

print(
    result.sort_values(
        "max_drawdown_pct",
        ascending=False
    ).head(10)
)

print("\nSaved:")
print(OUTPUT_FILE)

print("\nMaximum Drawdown Analysis Completed Successfully!")