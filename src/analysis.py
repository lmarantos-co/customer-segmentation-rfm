# RFM customer segmentation with scaled, log-transformed features.
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
ROOT=Path(__file__).resolve().parents[1]
SNAPSHOT=pd.Timestamp('2026-01-01')

def load_data():
    df=pd.read_csv(ROOT/'data/transactions.csv',parse_dates=['order_date'])
    assert df.order_id.is_unique and df.amount_eur.gt(0).all()
    assert (df.order_date<SNAPSHOT).all() and not df.isna().any().any()
    return df

def run():
    df=load_data();out=ROOT/'visualizations';out.mkdir(exist_ok=True)
    rfm=df.groupby('customer_id').agg(last_order=('order_date','max'),frequency=('order_id','nunique'),monetary_eur=('amount_eur','sum'))
    rfm['recency_days']=(SNAPSHOT-rfm.last_order).dt.days
    rfm=rfm.drop(columns='last_order')
    X=StandardScaler().fit_transform(np.log1p(rfm[['recency_days','frequency','monetary_eur']]))
    model=KMeans(n_clusters=3,n_init=20,random_state=42)
    rfm['cluster']=model.fit_predict(X)
    silhouette=float(silhouette_score(X,rfm.cluster))
    summary=rfm.groupby('cluster').agg(customers=('frequency','size'),median_recency_days=('recency_days','median'),median_orders=('frequency','median'),median_spend_eur=('monetary_eur','median')).sort_values('median_spend_eur',ascending=False)
    rfm.to_csv(ROOT/'reports/customer_segments.csv',index_label='customer_id')
    fig,ax=plt.subplots(figsize=(8,5))
    for label,seg in rfm.groupby('cluster'):
        ax.scatter(seg.recency_days,seg.monetary_eur,s=30,alpha=.65,label=f'Cluster {label}')
    ax.set(title='RFM: recency vs total spend',xlabel='Days since last order',ylabel='Total spend (€)');ax.legend();fig.tight_layout();fig.savefig(out/'rfm_segments.png',dpi=150);plt.close(fig)
    fig,ax=plt.subplots(figsize=(8,5));summary[['median_recency_days','median_orders']].plot.bar(ax=ax)
    ax.set(title='Typical recency and frequency by cluster',xlabel='K-means cluster');fig.tight_layout();fig.savefig(out/'cluster_profiles.png',dpi=150);plt.close(fig)
    top=int(summary.index[0]);n_customers=len(rfm)
    report=f'''# Customer Segmentation — Executive Results

**Data:** {len(df):,} synthetic orders from **{n_customers}** fictional customers, snapshot 2026-01-01.

- K-means clusters: **3** (fixed for demonstration).
- Silhouette score on scaled log-RFM features: **{silhouette:.3f}**.
- Cluster with highest median monetary value: **{top}**, {int(summary.loc[top,'customers'])} customers, median total spend €{summary.loc[top,'median_spend_eur']:,.0f}.

## Segment profiles

{summary.round(1).to_markdown()}

## Suggested next steps
Compare future repeat-purchase behavior and run controlled reactivation experiments. **Cluster IDs are arbitrary** and do not by themselves imply loyalty, churn, or customer need. The silhouette score on a single synthetic dataset does not establish operational usefulness.
'''
    (ROOT/'reports/results.md').write_text(report,encoding='utf-8')
    print(report)
    return {'customers':n_customers,'orders':len(df),'clusters':3,'silhouette':silhouette,'highest_spend_cluster':top}

if __name__=='__main__':run()
