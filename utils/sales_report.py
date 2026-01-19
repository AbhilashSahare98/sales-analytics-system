import os
from datetime import datetime

# Import every function the report generator needs
from utils.data_processor import (
    calculate_total_revenue, 
    daily_sales_trend, 
    find_peak_sales_day, 
    low_performing_products,
    region_wise_sales,    
    customer_analysis
)

def generate_sales_report(transactions, enriched_list, output_file='output/sales_report.txt'):
    """Generates a full 8-section report using manual analysis functions."""
    
    try:
        # --- DATA GATHERING ---
        total_rev = calculate_total_revenue(transactions)
        reg_stats = region_wise_sales(transactions)
        
        # Note: Since 'top_selling_products' might not be in your processor, 
        # we calculate it here directly to avoid errors.
        prod_counts = {}
        for tx in transactions:
            name = tx['ProductName']
            prod_counts[name] = prod_counts.get(name, 0) + tx['Quantity']
        top_prods = sorted(prod_counts.items(), key=lambda x: x[1], reverse=True)[:5]
        
        top_custs = customer_analysis(transactions)
        daily_trend = daily_sales_trend(transactions)
        peak_day, peak_rev, peak_tx = find_peak_sales_day(transactions)
        low_prods = low_performing_products(transactions, threshold=10)
        
        total_count = len(transactions)
        avg_ov = total_rev / total_count if total_count > 0 else 0
        dates = [t['Date'] for t in transactions]

        report = []

        # 1. HEADER
        report.append("=" * 65)
        report.append(f"{'SALES ANALYTICS REPORT':^65}")
        report.append(f"{f'Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}':^65}")
        report.append(f"{f'Records Processed: {total_count}':^65}")
        report.append("=" * 65 + "\n")

        # 2. OVERALL SUMMARY
        report.append("OVERALL SUMMARY")
        report.append("-" * 65)
        report.append(f"Total Revenue:       ₹{total_rev:,.2f}")
        report.append(f"Total Transactions:  {total_count}")
        report.append(f"Average Order Value: ₹{avg_ov:,.2f}")
        report.append(f"Date Range:          {min(dates)} to {max(dates)}\n")

        # 3. REGION-WISE PERFORMANCE
        report.append("REGION-WISE PERFORMANCE")
        report.append("-" * 65)
        report.append(f"{'Region':<15} {'Sales Amount':<18} {'% of Total':<15} {'Count':<10}")
        for reg, stats in reg_stats.items():
            report.append(f"{reg:<15} ₹{stats['total_sales']:<17,.2f} {stats['percentage']:>8.2f}% {stats['transaction_count']:>10}")
        report.append("")

        # 4. TOP 5 PRODUCTS
        report.append("TOP 5 PRODUCTS")
        report.append("-" * 65)
        report.append(f"{'Rank':<6} {'Product Name':<25} {'Qty Sold':<10}")
        for i, (name, qty) in enumerate(top_prods, 1):
            report.append(f"{i:<6} {name:<25} {qty:<10}")
        report.append("")

        # 5. TOP 5 CUSTOMERS
        report.append("TOP 5 CUSTOMERS")
        report.append("-" * 65)
        report.append(f"{'Rank':<6} {'Customer ID':<15} {'Total Spent':<18} {'Order Count':<12}")
        for i, (cid, stats) in enumerate(list(top_custs.items())[:5], 1):
            report.append(f"{i:<6} {cid:<15} ₹{stats['total_spent']:<17,.2f} {stats['purchase_count']:<12}")
        report.append("")

        # 6. DAILY SALES TREND
        report.append("DAILY SALES TREND")
        report.append("-" * 65)
        report.append(f"{'Date':<15} {'Revenue':<18} {'TXs':<10}")
        for date, stats in list(daily_trend.items())[:10]: # Showing first 10 days
            report.append(f"{date:<15} ₹{stats['revenue']:<17,.2f} {stats['transaction_count']:<10}")
        report.append("")

        # 7. PRODUCT PERFORMANCE ANALYSIS
        report.append("PRODUCT PERFORMANCE ANALYSIS")
        report.append("-" * 65)
        report.append(f"Best Selling Day:     {peak_day} (₹{peak_rev:,.2f})")
        low_names = [p[0] for p in low_prods]
        report.append(f"Low Performing Items: {', '.join(low_names) if low_names else 'None'}")
        report.append("")

        # 8. API ENRICHMENT SUMMARY
        enriched_count = sum(1 for tx in enriched_list if tx.get('API_Match'))
        success_rate = (enriched_count / total_count * 100) if total_count > 0 else 0
        
        report.append("API ENRICHMENT SUMMARY")
        report.append("-" * 65)
        report.append(f"Total Enriched:  {enriched_count}")
        report.append(f"Success Rate:    {success_rate:.2f}%")

        # --- SAVE TO FILE ---
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("\n".join(report))
        
        print(f"✓ Full report generated at: {output_file}")

    except Exception as e:
        print(f"❌ Error during report generation: {e}")