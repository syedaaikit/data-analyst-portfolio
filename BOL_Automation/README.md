# Bill of lading document automation (PDF → CSV → Power BI)

**Problem:** logistics teams often copy fields from PDF shipping documents into spreadsheets by hand. It is slow, and every typo flows into the reports.

**What this does:** an ETL pipeline in Python that reads unstructured PDFs, extracts the key shipping fields, saves a clean CSV and feeds a Power BI dashboard.

![BOL dashboard](bol_dashboard.png)

## Pipeline
1. **Extract:** `pdfplumber` reads each page of the PDF and pulls out fields such as shipper, consignee, gross weight and destination port.
2. **Transform:** text is cleaned and structured into one row per document, with a processing status.
3. **Load:** the CSV is saved to Google Drive from Colab, and Power BI reads it for the dashboard (documents processed, pages, extraction status, content preview).

## Files
| File | What it is |
|---|---|
| `BOL_Automation.ipynb` | The extraction notebook (Google Colab) |
| `Sample_BOL.pdf` | Sample input documents |
| `extracted_shipments (2).csv` | Output of the pipeline |
| `BOL DASHBOARD.pbix` | Power BI dashboard file |

Built as a demo with sample documents for Metric Mind Analytics. Next steps for a production version: handle scanned PDFs with OCR, validate extracted weights and ports against reference lists, and schedule the pipeline to run on new files automatically.
