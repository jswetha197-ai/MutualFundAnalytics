import pandas as pd

df = pd.read_csv("data/raw/08_investor_transactions.csv")

# Fix dates
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"], errors="coerce"
)

# Standardize transaction type
df["transaction_type"] = (
    df["transaction_type"]
    .str.strip()
    .str.title()
)

# Keep valid transaction types
valid = ["Sip", "Lumpsum", "Redemption"]
df = df[df["transaction_type"].isin(valid)]

# Amount > 0
df = df[df["amount_inr"] > 0]

# KYC validation
valid_kyc = ["Verified", "Pending", "Rejected"]
df = df[df["kyc_status"].isin(valid_kyc)]

df.to_csv(
    "data/processed/investor_transactions_clean.csv",
    index=False
)

print("Cleaned investor transactions saved")