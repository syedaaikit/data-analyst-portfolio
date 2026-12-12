# E-commerce order data cleaning (DEcode Labs internship)

**Goal:** make a 1,200-order e-commerce dataset reliable enough to report on, then show where revenue comes from and where it leaks.

## Cleaning steps
- Checked types and fixed inconsistencies, such as customer IDs stored as mixed objects and numbers.
- `CouponCode` was missing for 25.75% of orders. These were treated as "no coupon used" (business logic) instead of being filled statistically.
- Confirmed there are no duplicate rows and that every `OrderID` is unique.
- Validated `TotalPrice` and `TrackingNumber` so downstream reports can be trusted.

## Analysis
![Revenue by order status](images/revenue_by_order_status.png)

- Revenue by marketing channel: Instagram and Email bring in the most.
- Revenue by order status: a large share of order value sits in **cancelled, pending and returned** orders, which is revenue at risk rather than revenue earned.
- Order status mix by product category, to see whether any product has unusual cancellations or returns.

![Revenue by channel](images/revenue_by_channel.png)

## Files
| File | What it is |
|---|---|
| `data_cleaning.ipynb` | Cleaning and analysis notebook |
| `decode labs final.pbix` | Power BI report built on the cleaned data |
