from pathlib import Path
import pandas as pd

# ======================================
# Paths
# ======================================

BASE_DIR = Path(__file__).resolve().parent.parent

# ======================================
# Load Files
# ======================================

scheme = pd.read_csv(BASE_DIR / "data" / "processed" / "07_scheme_performance_clean.csv")

# Remove existing calculated columns if present
scheme = scheme.drop(
    columns=[
        "sharpe_ratio",
        "sortino_ratio",
        "alpha",
        "beta",
        "std_dev_ann_pct",
        "max_drawdown_pct"
    ],
    errors="ignore"
)

cagr = pd.read_csv(BASE_DIR / "data" / "processed" / "cagr_comparison.csv")
sharpe = pd.read_csv(BASE_DIR / "data" / "processed" / "sharpe_sortino.csv")
alpha = pd.read_csv(BASE_DIR / "data" / "processed" / "alpha_beta.csv")
drawdown = pd.read_csv(BASE_DIR / "data" / "processed" / "max_drawdown.csv")

# ======================================
# Required Columns
# ======================================

cagr = cagr[[
    "amfi_code",
    "CAGR_3Y"
]]

sharpe = sharpe[[
    "amfi_code",
    "sharpe_ratio"
]]

alpha = alpha[[
    "amfi_code",
    "alpha"
]]

drawdown = drawdown[[
    "amfi_code",
    "max_drawdown_pct"
]]

# ======================================
# Merge
# ======================================

df = scheme.merge(
    cagr,
    on="amfi_code",
    how="left"
)

df = df.merge(
    sharpe,
    on="amfi_code",
    how="left"
)

df = df.merge(
    alpha,
    on="amfi_code",
    how="left"
)

df = df.merge(
    drawdown,
    on="amfi_code",
    how="left"
)

# ======================================
# Rankings
# ======================================

df["rank_return"] = df["CAGR_3Y"].rank(
    ascending=False
)

df["rank_sharpe"] = df["sharpe_ratio"].rank(
    ascending=False
)

df["rank_alpha"] = df["alpha"].rank(
    ascending=False
)

df["rank_expense"] = df["expense_ratio_pct"].rank()

df["rank_drawdown"] = df["max_drawdown_pct"].rank()

# ======================================
# Normalize Rankings
# ======================================

n = len(df)

for col in [
    "rank_return",
    "rank_sharpe",
    "rank_alpha",
    "rank_expense",
    "rank_drawdown"
]:
    df[col] = (n - df[col]) / (n - 1)

# ======================================
# Composite Score
# ======================================

df["Fund_Score"] = (
      df["rank_return"] * 30
    + df["rank_sharpe"] * 25
    + df["rank_alpha"] * 20
    + df["rank_expense"] * 15
    + df["rank_drawdown"] * 10
)

df["Fund_Score"] = df["Fund_Score"].round(2)

# ======================================
# Overall Rank
# ======================================

df = df.sort_values(
    "Fund_Score",
    ascending=False
)

df["Overall_Rank"] = range(
    1,
    len(df) + 1
)

# ======================================
# Save
# ======================================

output = BASE_DIR / "data" / "processed" / "fund_scorecard.csv"

df.to_csv(
    output,
    index=False
)

print("\nTop 10 Funds\n")

print(
    df[
        [
            "Overall_Rank",
            "scheme_name",
            "Fund_Score"
        ]
    ].head(10)
)

print("\nSaved Successfully!")

print(output)

print("\nFund Scorecard Completed Successfully!")