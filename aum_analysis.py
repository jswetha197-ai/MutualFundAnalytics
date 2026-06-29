import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# -----------------------------
# Project Paths
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "raw" / "03_aum_by_fund_house.csv"
OUTPUT_DIR = BASE_DIR / "reports" / "charts"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv(DATA_FILE)

print("Columns:")
print(df.columns.tolist())

# -----------------------------
# Detect columns automatically
# -----------------------------
fund_col = None
year_col = None
aum_col = None

for col in df.columns:
    c = col.lower()

    if "fund" in c or "house" in c:
        fund_col = col

    elif "year" in c:
        year_col = col

    elif "aum" in c:
        aum_col = col

# -----------------------------
# If year column not present
# -----------------------------
if year_col is None:
    print("Year column not found.")
    print("Creating dummy year = 2025")
    df["Year"] = 2025
    year_col = "Year"

# -----------------------------
# Plot
# -----------------------------
plt.figure(figsize=(14,7))

sns.barplot(
    data=df,
    x=fund_col,
    y=aum_col,
    hue=year_col,
    palette="viridis"
)

plt.xticks(rotation=70)
plt.title("AUM Growth by Fund House")
plt.xlabel("Fund House")
plt.ylabel("AUM")

# -----------------------------
# Highlight SBI
# -----------------------------
for label in plt.gca().get_xticklabels():
    if "SBI" in label.get_text().upper():
        label.set_color("red")
        label.set_fontweight("bold")

plt.tight_layout()

# -----------------------------
# Save
# -----------------------------
output_file = OUTPUT_DIR / "aum_growth.png"

plt.savefig(output_file, dpi=300)

plt.show()

print(f"\nChart saved successfully:\n{output_file}")