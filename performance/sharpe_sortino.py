from pathlib import Path
import os
import numpy as np
import pandas as pd

# ============================================
# Project Paths
# ============================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "processed" / "02_nav_history_clean.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "sharpe_sortino.csv"

os.makedirs(BASE_DIR / "data" / "processed", exist_ok=True)

# ============================================
# Load NAV History
# ============================================

df = pd.read_csv(DATA_FILE)

print("Columns Found:")
print(df.columns.tolist())

# ============================================
# Detect Columns
# ============================================

date_col = "date"
scheme_col = "amfi_code"
nav_col = "nav"

df[date_col] = pd.to_datetime(df[date_col])
df[nav_col] = pd.to_numeric(df[nav_col], errors="coerce")

df = df.sort_values([scheme_col, date_col])

# ============================================
# Daily Returns
# ============================================

df["daily_return"] = (
    df.groupby(scheme_col)[nav_col]
      .pct_change()
)

# ============================================
# Risk Free Rate
# ============================================

RF = 0.065          # 6.5%
DAILY_RF = RF / 252

results = []

# ============================================
# Sharpe & Sortino
# ============================================

for fund, grp in df.groupby(scheme_col):

    returns = grp["daily_return"].dropna()

    if len(returns) < 30:
        continue

    mean_return = returns.mean()

    std = returns.std()

    downside = returns[returns < 0]

    downside_std = downside.std()

    annual_return = mean_return * 252
    annual_std = std * np.sqrt(252)

    if annual_std == 0 or np.isnan(annual_std):
        sharpe = np.nan
    else:
        sharpe = (annual_return - RF) / annual_std

    if downside_std == 0 or np.isnan(downside_std):
        sortino = np.nan
    else:
        annual_downside = downside_std * np.sqrt(252)
        sortino = (annual_return - RF) / annual_downside

    scheme_name = ""

    if "scheme_name" in grp.columns:
        scheme_name = grp["scheme_name"].iloc[0]

    results.append({
        "amfi_code": fund,
        "scheme_name": scheme_name,
        "sharpe_ratio": round(sharpe, 4),
        "sortino_ratio": round(sortino, 4),
        "std_dev_ann_pct": round(annual_std * 100, 2)
    })

# ============================================
# Save Results
# ============================================

result_df = pd.DataFrame(results)

result_df["Sharpe_Rank"] = result_df["sharpe_ratio"].rank(
    ascending=False,
    method="dense"
)

result_df["Sortino_Rank"] = result_df["sortino_ratio"].rank(
    ascending=False,
    method="dense"
)

result_df.to_csv(OUTPUT_FILE, index=False)

# ============================================
# Display Results
# ============================================

print("\nTop 10 Funds by Sharpe Ratio\n")

print(
    result_df.sort_values(
        "sharpe_ratio",
        ascending=False
    ).head(10)
)

print("\nSaved:")
print(OUTPUT_FILE)

print("\nSharpe & Sortino Analysis Completed Successfully!")