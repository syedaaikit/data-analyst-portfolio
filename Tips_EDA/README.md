# Restaurant tips: data cleaning and EDA

**Goal:** practise a realistic cleaning workflow, then turn a small transactions table into business insights.

**Data:** the seaborn `tips` dataset (244 restaurant bills), with missing values introduced on purpose to mimic data-entry errors.

**Steps:** fill missing values with the most common value, remove duplicates, encode categories, then analyse bills, customers and tips.

![Customers by day](images/customers_by_day.png)

## Findings
- Dinner bills average higher than lunch bills (about $21 vs $17).
- Saturday and Sunday are the busiest days; Friday is the quietest.
- Tips rise with the total bill.
- Smokers' and non-smokers' bills are broadly similar, with more spread among smokers.

Built during my data analytics internship at Elevvo Pathways.
