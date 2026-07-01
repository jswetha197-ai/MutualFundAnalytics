from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ==========================================================
# Project Paths
# ==========================================================

ROOT = Path(__file__).resolve().parent.parent

RAW = ROOT / "data" / "raw"
CHARTS = ROOT / "reports" / "charts"
PROCESSED = ROOT / "data" / "processed"

CHARTS.mkdir(parents=True, exist_ok=True)
PROCESSED.mkdir(parents=True, exist_ok=True)

# ==========================================================
# Load Files
# ==========================================================

nav = pd.read_csv(RAW / "02_nav_history.csv")
benchmark = pd.read_csv(RAW / "10_benchmark_indices.csv")
performance = pd.read_csv(RAW / "07_scheme_performance.csv")

# ==========================================================
# Convert Date
# ==========================================================

nav["date"] = pd.to_datetime(nav["date"])
benchmark["date"] = pd.to_datetime(benchmark["date"])

# ==========================================================
# Select Top 5 Funds
# ==========================================================

top5 = (
    performance
    .sort_values("return_3yr_pct", ascending=False)
    .head(5)
)

codes = top5["amfi_code"].tolist()

# ==========================================================
# Benchmark Returns
# ==========================================================

benchmark = benchmark.sort_values("date")

benchmark["benchmark_return"] = (
    benchmark.groupby("index_name")["close_value"]
    .pct_change()
)

# ==========================================================
# Plot
# ==========================================================

plt.figure(figsize=(14,7))

tracking_results = []

for code in codes:

    fund = nav[nav["amfi_code"] == code].copy()

    fund = fund.sort_values("date")

    fund = fund.tail(756)

    if len(fund) == 0:
        continue

    fund["normalized"] = (
        fund["nav"] /
        fund["nav"].iloc[0]
    ) * 100

    plt.plot(
        fund["date"],
        fund["normalized"],
        label=str(code)
    )

    # Daily Returns
    fund["fund_return"] = fund["nav"].pct_change()

    # Compare with Nifty100
    nifty100 = benchmark[
        benchmark["index_name"].str.contains("100", case=False, na=False)
    ][["date","benchmark_return"]]

    merged = pd.merge(
        fund[["date","fund_return"]],
        nifty100,
        on="date",
        how="inner"
    )

    merged.dropna(inplace=True)

    if len(merged) > 0:

        tracking_error = (
            np.std(
                merged["fund_return"] -
                merged["benchmark_return"]
            )
            * np.sqrt(252)
        )

        tracking_results.append({
            "amfi_code": code,
            "tracking_error": round(tracking_error,6)
        })

# ==========================================================
# Nifty50
# ==========================================================

nifty50 = benchmark[
    benchmark["index_name"].str.contains("50", case=False, na=False)
]

if len(nifty50):

    nifty50 = nifty50.tail(756)

    nifty50["normalized"] = (
        nifty50["close_value"] /
        nifty50["close_value"].iloc[0]
    ) * 100

    plt.plot(
        nifty50["date"],
        nifty50["normalized"],
        linewidth=3,
        label="Nifty 50"
    )

# ==========================================================
# Nifty100
# ==========================================================

nifty100 = benchmark[
    benchmark["index_name"].str.contains("100", case=False, na=False)
]

if len(nifty100):

    nifty100 = nifty100.tail(756)

    nifty100["normalized"] = (
        nifty100["close_value"] /
        nifty100["close_value"].iloc[0]
    ) * 100

    plt.plot(
        nifty100["date"],
        nifty100["normalized"],
        linewidth=3,
        label="Nifty 100"
    )

# ==========================================================
# Save Chart
# ==========================================================

plt.title("Top 5 Funds vs Nifty 50 & Nifty 100")

plt.xlabel("Date")

plt.ylabel("Normalized NAV (Base = 100)")

plt.legend()

plt.grid(alpha=0.3)

plt.tight_layout()

plt.savefig(
    CHARTS / "benchmark_comparison.png",
    dpi=300
)

plt.close()

# ==========================================================
# Save Tracking Error
# ==========================================================

tracking_df = pd.DataFrame(tracking_results)

tracking_df.to_csv(
    PROCESSED / "tracking_error.csv",
    index=False
)

print("\nBenchmark Comparison Chart Saved!")

print(CHARTS / "benchmark_comparison.png")

print("\nTracking Error Saved!")

print(PROCESSED / "tracking_error.csv")

print("\nBenchmark Analysis Completed Successfully!")