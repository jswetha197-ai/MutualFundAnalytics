import pandas as pd
import plotly.express as px
from pathlib import Path

# -----------------------------
# Project Paths
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "data" / "raw" / "04_monthly_sip_inflows.csv"
OUTPUT_DIR = BASE_DIR / "reports" / "charts"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv(DATA_FILE)

print("Columns:")
print(df.columns.tolist())

# -----------------------------
# Detect Columns Automatically
# -----------------------------
date_col = None
sip_col = None

for col in df.columns:
    c = col.lower()

    if "date" in c or "month" in c:
        date_col = col

    if "sip" in c or "inflow" in c:
        sip_col = col

# Convert date
df[date_col] = pd.to_datetime(df[date_col])

# -----------------------------
# Plot
# -----------------------------
fig = px.line(
    df,
    x=date_col,
    y=sip_col,
    title="Monthly SIP Inflows (2022-2025)",
    markers=True
)

# Highest SIP
max_row = df.loc[df[sip_col].idxmax()]

fig.add_annotation(
    x=max_row[date_col],
    y=max_row[sip_col],
    text=f"Highest: ₹{max_row[sip_col]:,.0f} Cr",
    showarrow=True,
    arrowhead=2
)

fig.update_layout(
    template="plotly_white",
    width=1200,
    height=650
)

# -----------------------------
# Save
# -----------------------------
html_file = OUTPUT_DIR / "sip_trend.html"
png_file = OUTPUT_DIR / "sip_trend.png"

fig.write_html(html_file)

try:
    fig.write_image(png_file)
    print("PNG Saved")
except:
    print("Install kaleido to export PNG")
    print("pip install kaleido")

fig.show()

print("SIP Trend Analysis Completed Successfully!")