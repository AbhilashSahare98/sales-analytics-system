"""Part 2: Data Processing (Lists, Dictionaries & Functions)

Task 2.1: Sales Summary Calculator
a) Calculates total revenue from all transactions

Returns: float (total revenue)"""

def calculate_total_revenue(transactions):
    total_revenue = 0.0

    for tx in transactions:
        try:
            # Extract quantity and unit price
            qty = int(tx.get('Quantity', 0))
            price = float(tx.get('UnitPrice', 0.0))
            
            total_revenue += (qty * price)
            
        except (ValueError, TypeError, KeyError):
            # Skip malformed entries
            continue 

    return round(total_revenue, 2)




"""b) Analyzes sales by region

    Returns: dictionary with region statistics"""

def region_wise_sales(transactions):
   
    if not transactions:
        return {}

    region_stats = {}
    grand_total_sales = 0.0

    # Aggregate totals and counts
    for tx in transactions:
        region = tx['Region']
        sales_amount = tx['Quantity'] * tx['UnitPrice']
        grand_total_sales += sales_amount

        if region not in region_stats:
            region_stats[region] = {'total_sales': 0.0, 'transaction_count': 0}
        
        region_stats[region]['total_sales'] += sales_amount
        region_stats[region]['transaction_count'] += 1

    # Calculate percentages
    for region in region_stats:
        total = region_stats[region]['total_sales']
       
        # Avoid division by zero
        percentage = (total / grand_total_sales * 100) if grand_total_sales > 0 else 0
        region_stats[region]['percentage'] = round(percentage, 2)
      
        # Clean up the total_sales format
        region_stats[region]['total_sales'] = round(total, 2)

    # Convert to a list of tuples to sort, then back to dictionary
    # Descending order based on total_sales
    sorted_regions = sorted(
        region_stats.items(), 
        key=lambda x: x[1]['total_sales'], 
        reverse=True
    )

    return dict(sorted_regions)




"""c) Finds top n products by total quantity sold

    Returns: list of tuples"""

def top_selling_products(transactions, n=5):
   
    if not transactions:
        return []

    # Dictionary to store {ProductName: [TotalQuantity, TotalRevenue]}
    product_stats = {}

    # Aggregate by ProductName
    for txn in transactions:
        try:
            product = str(txn.get("ProductName")).strip()
            quantity = int(txn.get("Quantity",))
            price = float(txn.get("UnitPrice"))
            revenue = quantity * price
        except (ValueError, TypeError, AttributeError):
            continue

        if not product:
            continue    

        if product not in product_stats:
            product_stats[product] = {
                'total_quantity': 0,
                'total_revenue': 0.0        
            }
 
        product_stats[product]['total_quantity'] += quantity
        product_stats[product]['total_revenue'] += revenue

    # Sort products by total quantity sold
    sorted_products = sorted(
        product_stats.items(),
        key=lambda item: item[1]['total_quantity'],
        reverse=True
    )
    # Prepare top n list
    top_n_products = [
        (
            product,
            stats['total_quantity'],
            round(stats['total_revenue'], 2)
        )
        for product, stats in sorted_products[:n]
    ]
    # Return top n items
    return top_n_products




"""d) Analyzes customer purchase patterns

    Returns: dictionary of customer statistics"""

def customer_analysis(transactions):
    
    if not transactions:
        return {}

    customer_stats = {}

    # Aggregate data by CustomerID
    for txn in transactions:
        cust_id = str(txn.get("CustomerID")).strip()
        product = str(txn.get("ProductName")).strip()
        quantity = int(txn.get("Quantity"))
        price = float(txn.get("UnitPrice"))
        amount = quantity * price

        if cust_id not in customer_stats:
            customer_stats[cust_id] = {
                'total_spent': 0.0,
                'purchase_count': 0,
                # Use a set to handle unique products automatically
                'products_set': set()  
            }

       # Update stats 
        customer_stats[cust_id]['total_spent'] += amount
        customer_stats[cust_id]['purchase_count'] += 1
        customer_stats[cust_id]['products_set'].add(product)

    # Calculate averages and convert sets to lists
    final_analysis = {}
    for cust_id, data in customer_stats.items():
        total = data['total_spent']
        count = data['purchase_count']
        
        avg_value = total / count if count > 0 else 0
        
        final_analysis[cust_id] = {
            'total_spent': round(total, 2),
            'purchase_count': count,
            'avg_order_value': round(avg_value, 2),
            # Convert set to sorted list for a clean output
            'products_bought': sorted(list(data['products_set']))
        }

    # Sort by total_spent descending
    sorted_customers = sorted(
        final_analysis.items(),
        key=lambda x: x[1]['total_spent'],
        reverse=True
    )

    return dict(sorted_customers)




"""Task 2.2: Date-based Analysis
a) Analyzes sales trends by date

    Returns: dictionary sorted by date"""

def daily_sales_trend(transactions):
   
    if not transactions:
        return {}

    daily_stats = {}

    # Aggregate data by Date
    for txn in transactions:
        date = str(txn.get("Date")).strip()
        cust_id = str(txn.get("CustomerID")).strip()
        amount = int(txn.get("Quantity")) * float(txn.get("UnitPrice"))

        if date not in daily_stats:
            daily_stats[date] = {
                'revenue': 0.0,
                'transaction_count': 0,
                'customer_set': set() # To track unique customers
            }
        
        daily_stats[date]['revenue'] += amount
        daily_stats[date]['transaction_count'] += 1
        daily_stats[date]['customer_set'].add(cust_id)

    # Format and calculate unique customer counts
    formatted_trend = {}
    for date, data in daily_stats.items():
        formatted_trend[date] = {
            'revenue': round(data['revenue'], 2),
            'transaction_count': data['transaction_count'],
            'unique_customers': len(data['customer_set'])
        }

    # Sort chronologically by Date
    sorted_trend = dict(sorted(formatted_trend.items(), key =lambda x: x[0]))

    return dict(sorted_trend)




"""b) Identifies the date with highest revenue

    Returns: tuple (date, revenue, transaction_count)"""

def find_peak_sales_day(transactions):
    
    if not transactions:
        return None

    # Aggregate revenue and count by date
    daily_totals = {}
    for txn in transactions:
        date = str(txn.get("Date")).strip()
        quantity = int(txn.get("Quantity"))
        price = float(txn.get("UnitPrice"))
        revenue = quantity * price

        if date not in daily_totals:
            daily_totals[date] = {
                'revenue': 0.0, 
                'count': 0
            }

        daily_totals[date]['revenue'] += revenue
        daily_totals[date]['count'] += 1

    # Find the date with the maximum revenue
    peak_date = max(daily_totals, key=lambda d: daily_totals[d]['revenue'])
    
    peak_metrics = daily_totals[peak_date]

    # Return as a tuple in the required format
    return (
        peak_date, 
        round(peak_metrics['revenue'], 2), 
        peak_metrics['count']
    )




"""Task 2.3: Product Performance
a)  Identifies products with low sales

    Returns: list of tuples"""

def low_performing_products(transactions, threshold=10):
   
    if not transactions:
        return []

    product_stats = {}

    # Aggregate data by ProductName
    for tx in transactions:
        name = tx['ProductName']
        qty = tx['Quantity']
        revenue = tx['Quantity'] * tx['UnitPrice']

        if name not in product_stats:
            product_stats[name] = {'total_qty': 0, 'total_rev': 0.0}
        
        product_stats[name]['total_qty'] += qty
        product_stats[name]['total_rev'] += revenue

    # Filter by threshold and convert to list of tuples
    # Format: (ProductName, TotalQuantity, TotalRevenue)
    low_performers = []
    for name, stats in product_stats.items():
        if stats['total_qty'] < threshold:
            low_performers.append((
                name, 
                stats['total_qty'], 
                round(stats['total_rev'], 2)
            ))

    # Sort by TotalQuantity ascending (lowest sales first)
    low_performers.sort(key=lambda x: x[1])

    return low_performers