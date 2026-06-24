import pandas as pd

print("Investor Transactions Columns:")
print(pd.read_csv("data/raw/08_investor_transactions.csv").columns.tolist())

print("\nScheme Performance Columns:")
print(pd.read_csv("data/raw/07_scheme_performance.csv").columns.tolist())