import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# -----------------------------
# Project Paths
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent

DATA_FILE = BASE_DIR / "data" / "raw" / "08_investor_transactions.csv"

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
age_col = None
gender_col = None
sip_col = None

for col in df.columns:
    c = col.lower()

    if "age" in c:
        age_col = col

    elif "gender" in c:
        gender_col = col

    elif "sip" in c or "amount" in c:
        sip_col = col

# -----------------------------
# Age Group Pie Chart
# -----------------------------
plt.figure(figsize=(6,6))

df[age_col].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.ylabel("")
plt.title("Age Group Distribution")

plt.savefig(
    OUTPUT_DIR/"age_group.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# -----------------------------
# Gender Pie Chart
# -----------------------------
plt.figure(figsize=(6,6))

df[gender_col].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.ylabel("")
plt.title("Gender Distribution")

plt.savefig(
    OUTPUT_DIR/"gender_split.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# -----------------------------
# SIP Amount Boxplot
# -----------------------------
plt.figure(figsize=(9,5))

sns.boxplot(
    x=age_col,
    y=sip_col,
    data=df
)

plt.title("SIP Amount by Age Group")

plt.savefig(
    OUTPUT_DIR/"age_boxplot.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Demographics Charts Saved Successfully!")