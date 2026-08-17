
import pandas as pd

df = pd.read_csv("superstore.csv")

df = df.drop(columns=["记录数"])

df.to_csv("superstore_clean.csv", index=False)

print("Done")