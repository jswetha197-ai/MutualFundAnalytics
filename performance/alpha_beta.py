from pathlib import Path
import os
import pandas as pd
import numpy as np
from scipy.stats import linregress

# ============================================
# Project Paths
# ============================================

BASE_DIR = Path(__file__).resolve().parent.parent

NAV_FILE = BASE_DIR / "data" / "processed" / "02_nav_history_clean.csv"
BENCHMARK_FILE = BASE_DIR / "data" / "processed" / "10_benchmark_indices_clean.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "alpha_beta.csv"

os.makedirs(BASE_DIR / "data" / "processed", exist_ok=True)

# ============================================
# Load Data
# ============================================

nav = pd.read_csv(NAV_FILE)
benchmark = pd.read_csv(BENCHMARK_FILE)

print("NAV Columns:")
print(nav.columns.tolist())

print("\nBenchmark Columns:")
print(benchmark.columns.tolist())

# ============================================
# Convert Data Types
# ============================================

nav["date"] = pd.to_datetime(nav["date"])
benchmark["date"] = pd.to_datetime(benchmark["date"])

nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")
benchmark["close_value"] = pd.to_numeric(
    benchmark["close_value"],
    errors="coerce"
)

# ============================================
# Daily Returns
# ============================================

nav = nav.sort_values(["amfi_code", "date"])

nav["fund_return"] = (
    nav.groupby("amfi_code")["nav"]
       .pct_change()
)

benchmark = benchmark.sort_values("date")

benchmark["benchmark_return"] = (
    benchmark["close_value"].pct_change()
)

benchmark_returns = benchmark[
    ["date", "benchmark_return"]
]

# ============================================
# Alpha & Beta
# ============================================

results = []

for fund, grp in nav.groupby("amfi_code"):

    temp = grp.merge(
        benchmark_returns,
        on="date",
        how="inner"
    )

    temp = temp.dropna()

    if len(temp) < 30:
        continue

    slope, intercept, r_value, p_value, std_err = linregress(
        temp["benchmark_return"],
        temp["fund_return"]
    )

    alpha = intercept * 252
    beta = slope

    scheme = ""

    if "scheme_name" in grp.columns:
        scheme = grp["scheme_name"].iloc[0]

    results.append({
        "amfi_code": fund,
        "scheme_name": scheme,
        "alpha": round(alpha, 4),
        "beta": round(beta, 4),
        "r_squared": round(r_value**2, 4)
    })

result = pd.DataFrame(results)

result.to_csv(
    OUTPUT_FILE,
    index=False
)

print("\nTop 10 Funds")

print(
    result.sort_values(
        "alpha",
        ascending=False
    ).head(10)
)

print("\nSaved:")
print(OUTPUT_FILE)

print("\nAlpha & Beta Analysis Completed Successfully!")