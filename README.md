# Sales Data Analytics System 

A Python-based end-to-end Sales Analytics System that reads raw sales data, cleans and validates transactions, applies optional filters, enriches data using an external product catalog (API), performs analytics, and generates a comprehensive text report.

## Key Features
- **Data Ingestion:** Robust reading of pipe-delimited (`|`) text files with configurable encoding.
- **Cleaning & Validation:** Automated parsing of raw strings into typed dictionaries with error handling.
- **Advanced Analytics:**
  - Revenue calculation and peak sales day detection.
  - Region-wise performance metrics (Total Sales, Contribution %).
  - Customer behavior analysis (AOV, purchase frequency).
  - Product trends (Top selling vs. Low performing).
- **API Integration:** Fetches external product catalogs and uses fuzzy/title matching to enrich sales records.
- **Reporting:** Generates a professional, text-based dashboard saved to `output/sales_report.txt`.

## Repository Structure

sales-analytics-system/
  ├── README.md
  ├── main.py                           # Orchestrates the entire workflow
  ├── utils/
  │   ├── __init__.py                   # Makes utils a package
  |   ├──file_handler.py                # File reading, parsing, validation
  │   ├── data_processor.py             # Sales analytics & calculations
  │   ├── api_handler.py                # API Fetching and Data Enrichment
  |   └── sales_report.py               # Report Formatting and Generation
  ├── data/
  │   ├── sales_data.txt                # Raw transaction data
  │   └── enriched_data.txt             # API-enriched sales records
  ├── output/
  └── requirements.txt                  # Project dependencies (requests)

## How to Run the Project

**From the root directory (sales-analytics-system/), run:**

python main.py

## Execution Workflow

**The program follows a 10-step execution flow:**

1. Displays welcome banner
2. Reads sales data file (handles encoding issues)
3. Parses and cleans raw transactions
4. Displays available filter options
   Regions
   Transaction amount range
5. Accepts optional user filters
6. Validates transactions
7. Performs sales analysis
8. Fetches product data from external API
9. Enriches sales data and saves to file
10. Generates a detailed analytics report

## Sales Analytics Report

**Path:**

output/sales_report.txt

**Includes:**

- Overall summary
- Region-wise performance
- Top products & customers
- Daily sales trends
- Product performance analysis
- API enrichment summary

## Error Handling

**The system is designed to be robust:**

- Handles missing files
- Handles invalid data
- Prevents crashes using try-except
- Displays user-friendly error messages

## Key Features

- Encoding-safe file reading
- Data validation & filtering
- Modular, clean code structure
- API-based data enrichment
- Well-formatted text report