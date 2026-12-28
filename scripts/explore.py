import pandas as pd

df = pd.read_excel("data/Online Retail.xlsx")
print(df.shape)
print(df.isna().sum())
print("Duplicates:", df.duplicated().sum())
