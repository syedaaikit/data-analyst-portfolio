# Customer segmentation with RFM analysis

**Question:** which customers drive the business, and which ones are slipping away?

**Data:** [UCI Online Retail dataset](https://archive.ics.uci.edu/dataset/352/online+retail): about 540,000 transactions from a UK online gift retailer (Dec 2010 to Dec 2011).

**Method:** every customer gets a 1 to 5 score for **Recency** (days since last purchase), **Frequency** (number of purchases) and **Monetary value** (total spend). The combined score places them in one of four segments: Champions, Loyal, At Risk and Lost.

![Average days since last purchase by segment](images/recency_by_segment.jpg)

## Findings
- Champions last bought about **19 days** ago on average; Lost customers about **217 days** ago.
- A small group of top-scoring (5-5-5) customers brings in a large share of revenue; the notebook exports them as a VIP list.
- The recency vs frequency heatmap shows where most customers sit and which group a win-back campaign should target.

![Recency vs frequency heatmap](images/recency_frequency_heatmap.jpg)

## Recommended actions
- **Champions:** reward and ask for referrals.
- **Loyal:** upsell and introduce new products.
- **At Risk:** win-back campaign before they lapse.
- **Lost:** low-cost reactivation only.

Open `RFM_Customer_Segmentation.ipynb` in Colab to reproduce every number. Built during my data analytics internship at Elevvo Pathways.
