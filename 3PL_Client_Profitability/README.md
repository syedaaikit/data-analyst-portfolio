# 3PL client profitability (cost-to-serve)

**Question:** a third-party logistics (3PL) warehouse bills clients from a rate card, but the real cost of serving each client depends on returns, kitting, storage time and carrier surcharges. Which clients actually make money?

**Data:** synthetic. "Sample 3PL Co." and its 12 clients are fictional; a year (Jan to Dec 2026) of monthly volumes, rates and costs was generated to behave like a small e-commerce 3PL. The method is what carries over to a real warehouse's export.

![Margin by client](images/margin.png)

## Findings (sample data)
- Revenue $5.26M, contribution $464k: an 8.8% margin overall.
- **Urban Thread is the #2 client by revenue (13.5%) but earns only 2.8% of profit.** 28% of its orders come back, and returns are billed at $3.50 against about $9.50 of handling cost.
- 5 of 12 clients run below a 5% margin; Petal & Co loses money on underpriced kitting.
- Three targeted fixes (bill returns at cost, reprice kitting from $1.25 to $5.50, pass on carrier surcharges) add about **$223k a year** and lift the margin from 8.8% to 12.5%.

![Revenue share vs profit share](images/share.png)

## Method
Contribution = revenue billed (pick & pack, storage, returns, kitting, shipping, account fee) minus direct costs (labour at standard task times × $19/hour, packaging, pallet storage, carrier cost including surcharges, account-management time). Overheads are not allocated.

## Files
| File | What it is |
|---|---|
| `Metric_Mind_Sample_Client_Profitability_Report.pdf` | The 2-page report a 3PL would receive |
| `Metric_Mind_Sample_Client_Profitability_Model.xlsx` | Client P&L with live formulas, assumptions and monthly activity |
| `sample_3pl_activity_2026.csv` | Raw monthly activity by client |
| `code/` | Run the four scripts in order from inside `code/` to rebuild everything |

```bash
cd code
pip install pandas numpy matplotlib openpyxl reportlab
python 1_build_data.py && python 2_analysis_and_charts.py && python 3_excel_model.py && python 4_pdf_report.py
```

This is the worked example behind the fixed-price pilot I offer through Metric Mind Analytics.
