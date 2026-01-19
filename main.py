import os
from utils.file_handler import read_sales_data, parse_transactions, validate_and_filter 
from utils.data_processor import daily_sales_trend, find_peak_sales_day, low_performing_products, customer_analysis, calculate_total_revenue
from utils.api_handler import fetch_external_catalog, enrich_sales_data, create_product_mapping
from utils.sales_report import generate_sales_report
def main():
    try:
        print("=" * 40)
        print(f"{'SALES ANALYTICS SYSTEM':^40}")
        print("=" * 40 + "\n")

        # [1/10] Reading sales data
        print("[1/10] Reading sales data...")
        if not os.path.exists('sales_data.txt'):
            print("❌ Error: 'sales_data.txt' not found.")
            return

        raw_lines = read_sales_data('sales_data.txt', 'utf-8')

        if not raw_lines or len(raw_lines) <= 1:
            print("❌ Error: No transaction data found in file.")
            return

        print(f"✓ Successfully read {len(raw_lines)} lines")

        # [2/10] Parsing and cleaning data
        print("\n[2/10] Parsing and cleaning data...")
        parsed_transactions = parse_transactions(raw_lines)

        if not parsed_transactions:
            print("❌ Error: No records could be parsed.")
            return

        print(f"✓ Parsed {len(parsed_transactions)} records")

        # [3/10] Filter Options
        temp_valid, _, _ = validate_and_filter(parsed_transactions)

        available_regions = sorted(
            set(tx['Region'] for tx in temp_valid if tx.get('Region'))
        ) if temp_valid else []

        totals = [tx['Quantity'] * tx['UnitPrice'] for tx in temp_valid] if temp_valid else []
        min_amt, max_amt = (min(totals), max(totals)) if totals else (0, 0)

        print("\n[3/10] Filter Options Available:")
        print(f"Regions: {', '.join(available_regions) if available_regions else 'None'}")
        print(f"Amount Range: ₹{min_amt:,.0f} - ₹{max_amt:,.0f}\n")

        do_filter = input("Do you want to filter data? (y/n): ").strip().lower()
        region_filter = None
        min_filter = 0.0

        if do_filter == 'y':
            region_filter = input("Enter Region (or blank): ").strip()
            min_input = input("Enter minimum transaction amount: ").strip()
            min_filter = float(min_input) if min_input else 0.0

        # [4/10] Validation
        print("\n[4/10] Validating transactions...")
        valid_transactions, inv_count, summary = validate_and_filter(
            parsed_transactions,
            region =region_filter if region_filter else None,
            min_amount=min_filter
        )
        print(f"✓ Valid: {len(valid_transactions)} | Invalid: {inv_count}")

        # [5/10] Analysis
        print("\n[5/10] Analyzing sales data...")
        print("✓ Analysis complete")

        # [6/10] API Fetch
        print("\n[6/10] Fetching product data from API...")
        products = fetch_external_catalog()
        product_mapping = create_product_mapping(products)
        print(f"✓ Fetched {len(product_mapping)} products")

        # [7/10] Enrichment
        print("\n[7/10] Enriching sales data...")
        enriched_list = enrich_sales_data(valid_transactions, product_mapping)

        success_count = sum(1 for tx in enriched_list if tx['API_Match'])
        pct = (success_count / len(valid_transactions) * 100) if valid_transactions else 0
        print(f"✓ Enriched {success_count}/{len(valid_transactions)} transactions ({pct:.1f}%)")

        # [8/10] Save
        print("\n[8/10] Saving enriched data...")
        print("✓ Saved to: data/enriched_sales_data.txt")

        # [9/10] Report
        print("\n[9/10] Generating report...")
        generate_sales_report(valid_transactions, enriched_list)
        print("✓ Report saved to: output/sales_report.txt")

        # [10/10] Done
        print("\n[10/10] Process Complete!")
        print("=" * 40)

    except ValueError as e:
        print(f"\n❌ Input Error: {e}")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")

if __name__ == "__main__":
    main()