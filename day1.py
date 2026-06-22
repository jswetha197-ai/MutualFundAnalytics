import pandas as pd
import numpy as np

data = {
    "Fund": ["Fund A", "Fund B", "Fund C"],
    "NAV": [25.6, 18.4, 32.1]
}

df = pd.DataFrame(data)

print("Dataset:")
print(df)

print("\nAverage NAV:")
print(df["NAV"].mean())