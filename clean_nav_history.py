import pandas as pd

df = pd.read_csv("data/raw/02_nav_history.csv")

print("Original Shape:", df.shape)

# Convert date column
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Sort data
df = df.sort_values(["amfi_code", "date"])

# Remove duplicates
df = df.drop_duplicates()

# Keep only positive NAV
df = df[df["nav"] > 0]

# Fill missing NAV values
df["nav"] = df.groupby("amfi_code")["nav"].ffill()

# Save cleaned file
df.to_csv("data/processed/nav_history_clean.csv", index=False)

print("Cleaned Shape:", df.shape)
print("Saved successfully!")