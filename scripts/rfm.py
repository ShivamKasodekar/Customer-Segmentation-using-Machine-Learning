import pandas as pd

df = pd.read_csv("data/clean.csv", parse_dates=["InvoiceDate"])
today = df["InvoiceDate"].max() + pd.Timedelta(days=1)

rfm = df.groupby("CustomerID").agg(
    Recency=("InvoiceDate", lambda s: (today - s.max()).days),
    Frequency=("InvoiceNo", "nunique"),
    Monetary=("Sales", "sum"),
)
rfm.to_csv("results/rfm.csv")
print("Customers:", len(rfm))
print("Revenue:", round(rfm["Monetary"].sum()))
