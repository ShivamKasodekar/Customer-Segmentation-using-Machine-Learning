# Customer Segmentation using Machine Learning

RFM analysis and K-Means clustering of online retail transactions (Dec 2010 to Dec 2011).

## Results
- 541,909 raw rows cleaned to 392,692 purchase records.
- 4,338 customers, about 8.89 million GBP in analyzed revenue.

| Segment | Customers | Revenue | Suggested action |
|---|---|---|---|
| Champions | 16.3% | 64.7% | Loyalty rewards |
| Regular, cooling off | 27.0% | 23.8% | Re-engage, cross-sell |
| Recent, low spend | 19.3% | 5.1% | Encourage repeat orders |
| Inactive | 37.3% | 6.3% | Low-cost win-back |

![Segments](results/segments.png)

## Why 4 clusters
Two clusters had the highest silhouette score (0.433, against 0.337 for four).
Four were chosen because they give more useful marketing groups.

## Run it
Download the data from the UCI link below and place `Online Retail.xlsx` in `data/`.
```
pip install -r requirements.txt
python scripts/clean.py
python scripts/rfm.py
python scripts/cluster.py
```

## Data
Online Retail, UCI Machine Learning Repository (CC BY 4.0):
https://archive.ics.uci.edu/dataset/352/online+retail
