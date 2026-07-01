from pathlib import Path
import os
import pandas as pd

# ============================================
# Project Paths
# ============================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "processed" / "07_scheme_performance_clean.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "cagr_comparison.csv"

os.makedirs(BASE_DIR / "reports" / "charts", exist_ok=True)
os.makedirs(BASE_DIR / "data" / "processed", exist_ok=True)

# ============================================
# Load Dataset
# ============================================

print("Loading Scheme Performance Dataset...")

df = pd.read_csv(DATA_FILE)

print("\nColumns Found:")
print(df.columns.tolist())

# ============================================
# Convert Numeric Columns
# ============================================

return_cols = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct"
]

for col in return_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# ============================================
# Rename Columns
# ============================================

df.rename(columns={
    "return_1yr_pct": "CAGR_1Y",
    "return_3yr_pct": "CAGR_3Y",
    "return_5yr_pct": "CAGR_5Y"
}, inplace=True)

# ============================================
# Rank Funds
# ============================================

df["Rank_1Y"] = df["CAGR_1Y"].rank(ascending=False, method="dense")
df["Rank_3Y"] = df["CAGR_3Y"].rank(ascending=False, method="dense")
df["Rank_5Y"] = df["CAGR_5Y"].rank(ascending=False, method="dense")

# ============================================
# Save Output
# ============================================

df.to_csv(OUTPUT_FILE, index=False)

print("\nSaved:")
print(OUTPUT_FILE)

# ============================================
# Display Top Funds
# ============================================

print("\nTop 10 Funds by 3-Year CAGR\n")

print(
    df.sort_values("CAGR_3Y", ascending=False)[[
        "scheme_name",
        "CAGR_1Y",
        "CAGR_3Y",
        "CAGR_5Y",
        "Rank_3Y"
    ]].head(10)
)

print("\nCAGR Analysis Completed Successfully!")