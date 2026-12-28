import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

rfm = pd.read_csv("results/rfm.csv", index_col="CustomerID")
X = StandardScaler().fit_transform(np.log1p(rfm))

# Compare different numbers of clusters
for k in range(2, 9):
    model = KMeans(n_clusters=k, n_init=20, random_state=42).fit(X)
    print(k, "silhouette:", round(silhouette_score(X, model.labels_), 3))

# 4 groups chosen for business use (2 has the highest silhouette score)
rfm["Cluster"] = KMeans(n_clusters=4, n_init=20, random_state=42).fit_predict(X)

summary = rfm.groupby("Cluster").agg(
    Customers=("Recency", "size"),
    Recency=("Recency", "median"),
    Frequency=("Frequency", "median"),
    Monetary=("Monetary", "median"),
    Revenue=("Monetary", "sum"),
)
summary["Customer_%"] = (summary["Customers"] / len(rfm) * 100).round(1)
summary["Revenue_%"] = (summary["Revenue"] / rfm["Monetary"].sum() * 100).round(1)

# Name clusters by median spend, highest first
order = summary["Monetary"].sort_values(ascending=False).index
names = dict(zip(order, ["Champions", "Regular, cooling off",
                         "Recent, low spend", "Inactive"]))
summary.insert(0, "Segment", summary.index.map(names))
rfm["Segment"] = rfm["Cluster"].map(names)

rfm.to_csv("results/customer_segments.csv")
summary.to_csv("results/segment_summary.csv", index=False)
print(summary.to_string(index=False))

summary.set_index("Segment")[["Customer_%", "Revenue_%"]].plot.bar(rot=15, figsize=(9, 5))
plt.title("Share of customers and revenue by segment")
plt.tight_layout()
plt.savefig("results/segments.png", dpi=150)
