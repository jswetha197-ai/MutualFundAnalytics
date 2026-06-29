import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path

# --------------------------
# Paths
# --------------------------
BASE_DIR = Path(__file__).resolve().parent

DATA = BASE_DIR / "data" / "raw" / "02_nav_history.csv"

OUTPUT = BASE_DIR / "reports" / "charts"
OUTPUT.mkdir(parents=True, exist_ok=True)

# --------------------------
# Load data
# --------------------------
df = pd.read_csv(DATA)

print(df.columns.tolist())

df["date"] = pd.to_datetime(df["date"])

pivot = df.pivot(
    index="date",
    columns="amfi_code",
    values="nav"
)

returns = pivot.pct_change()

corr = returns.iloc[:, :10].corr()

plt.figure(figsize=(10,8))

sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("NAV Return Correlation Matrix")

plt.tight_layout()

plt.savefig(
    OUTPUT / "correlation_matrix.png",
    dpi=300
)

plt.close()

print("Correlation Matrix Saved Successfully!")