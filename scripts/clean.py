import os
import pandas as pd

os.makedirs("results", exist_ok=True)
df = pd.read_excel("data/Online Retail.xlsx")
print("Raw rows:", len(df))

df = df.drop_duplicates().dropna(subset=["CustomerID"])
df = df[~df["InvoiceNo"].astype(str).str.upper().str.startswith("C")]
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)].copy()
df["Sales"] = df["Quantity"] * df["UnitPrice"]

df.to_csv("data/clean.csv", index=False)
print("Clean rows:", len(df))
