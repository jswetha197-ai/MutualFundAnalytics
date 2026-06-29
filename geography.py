import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# -----------------------------
# Paths
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent

DATA = BASE_DIR / "data" / "raw" / "08_investor_transactions.csv"

OUTPUT = BASE_DIR / "reports" / "charts"
OUTPUT.mkdir(parents=True, exist_ok=True)

# -----------------------------
# Load data
# -----------------------------
df = pd.read_csv(DATA)

print(df.columns.tolist())

# -----------------------------
# Detect columns automatically
# -----------------------------
state_col = None
tier_col = None
amount_col = None

for col in df.columns:
    c = col.lower()

    if "state" in c:
        state_col = col

    elif "tier" in c or "city" in c:
        tier_col = col

    elif "amount" in c or "sip" in c:
        amount_col = col

# -----------------------------
# State-wise SIP Amount
# -----------------------------
state = df.groupby(state_col)[amount_col].sum().sort_values()

plt.figure(figsize=(10,6))
state.plot(kind="barh")

plt.title("State-wise SIP Amount")
plt.xlabel("Investment Amount")

plt.tight_layout()
plt.savefig(OUTPUT/"state_distribution.png",dpi=300)
plt.close()

# -----------------------------
# City Tier
# -----------------------------
tier = df[tier_col].value_counts()

plt.figure(figsize=(6,6))

plt.pie(
    tier,
    labels=tier.index,
    autopct="%1.1f%%"
)

plt.title("T30 vs B30 Distribution")

plt.savefig(
    OUTPUT/"city_tier.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("Geography Charts Saved Successfully!")