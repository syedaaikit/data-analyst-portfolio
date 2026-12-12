# Customer segmentation with RFM analysis

**Question:** which customers drive the business, and which ones are slipping away?

**Data:** [UCI Online Retail dataset](https://archive.ics.uci.edu/dataset/352/online+retail): about 540,000 transactions from a UK online gift retailer (Dec 2010 to Dec 2011).

**Method:** every customer gets a 1 to 5 score for **Recency** (days since last purchase), **Frequency** (number of purchases) and **Monetary value** (total spend). The combined score places them in one of four segments: Champions, Loyal, At Risk and Lost.

![Average days since last purchase by segment](images/recency_by_segment.png)

## Findings
After cleaning, 397,924 transactions from 4,339 customers were scored.

| Segment | Customers | Share of revenue | Avg days since last purchase |
|---|---|---|---|
| Champions | 1,268 | 74.5% | 20 |
| Loyal | 1,040 | 15.2% | 58 |
| At Risk | 1,149 | 8.1% | 107 |
| Lost | 882 | 2.2% | 219 |

- **29% of customers (Champions) bring in 74.5% of revenue.**
- **306 VIP customers (scored 5-5-5) alone bring in 40.1% of revenue**; the notebook exports them as a list for the sales team.
- 1,149 At Risk customers last bought over three months ago on average: the clearest target for a win-back campaign.

![Customer segments](images/segment_treemap.png)

![Recency vs frequency heatmap](images/recency_frequency_heatmap.png)

## Recommended actions
- **Champions:** reward and ask for referrals.
- **Loyal:** upsell and introduce new products.
- **At Risk:** win-back campaign before they lapse.
- **Lost:** low-cost reactivation only.

Open `RFM_Customer_Segmentation.ipynb` in Colab to reproduce every number. Built during my data analytics internship at Elevvo Pathways.
