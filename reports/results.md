# Customer Segmentation — Executive Results

**Data:** 2,101 synthetic orders from **220** fictional customers, snapshot 2026-01-01.

- K-means clusters: **3** (fixed for demonstration).
- Silhouette score on scaled log-RFM features: **0.501**.
- Cluster with highest median monetary value: **2**, 62 customers, median total spend €2,545.

## Segment profiles

|   cluster |   customers |   median_recency_days |   median_orders |   median_spend_eur |
|----------:|------------:|----------------------:|----------------:|-------------------:|
|         2 |          62 |                    12 |              20 |             2545.3 |
|         0 |          90 |                    35 |               8 |              483.1 |
|         1 |          68 |                   228 |               3 |              107   |

## Suggested next steps
Compare future repeat-purchase behavior and run controlled reactivation experiments. **Cluster IDs are arbitrary** and do not by themselves imply loyalty, churn, or customer need. The silhouette score on a single synthetic dataset does not establish operational usefulness.
