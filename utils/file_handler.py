"""Part 1: Data File Handler & Preprocessing (File I/O & Error Handling)
Task 1.1: Read Sales Data with Encoding Handling

 Returns: list of raw lines (strings)"""

import csv
# Function to read sales data from a file with specified encoding
def read_sales_data(filename, file_encoder):
    try:
        data = []
        with open(filename, mode='r', encoding = file_encoder) as file:
            file_content = csv.reader(file, delimiter = '|')

            header = next(file_content, None)

            for row in file_content:
                if row and any(field.strip() for field in row):
                    data.append('|'.join(row))
        return data
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        return []
    except Exception as e:
        print(f"An error occurred: {e}")
        return []
raw_lines = read_sales_data('sales_data.txt', 'utf-8')




"""Task 1.2: Parse and Clean Data
Parses raw lines into clean list of dictionaries

 Returns: list of dictionaries with keys:
    ['TransactionID', 'Date', 'ProductID', 'ProductName',
     'Quantity', 'UnitPrice', 'CustomerID', 'Region']"""

def parse_transactions(raw_lines):
  
  # Parse raw lines into structured transaction records
    parsed_transactions = []

    expected_fields = [
        'TransactionID', 'Date', 'ProductID', 'ProductName',
        'Quantity', 'UnitPrice', 'CustomerID', 'Region'
    ]

    for line in raw_lines:
        try:
            # Split by pipe
            parts = line.strip().split('|')

            # Skip rows with incorrect number of fields
            if len(parts) != 8:
                continue

            (
                transaction_id,
                date,
                product_id,
                product_name,
                quantity,
                unit_price,
                customer_id,
                region
            ) = parts

            # Handle commas in ProductName
            product_name = product_name.replace(',', '').strip()

            # Handle commas in numeric fields
            quantity = quantity.replace(',', '').strip()
            unit_price = unit_price.replace(',', '').strip()

            # Convert data types
            quantity = int(quantity)
            unit_price = float(unit_price)

            transaction = {
                'TransactionID': transaction_id.strip(),
                'Date': date.strip(),
                'ProductID': product_id.strip(),
                'ProductName': product_name,
                'Quantity': quantity,
                'UnitPrice': unit_price,
                'CustomerID': customer_id.strip(),
                'Region': region.strip()
            }

            parsed_transactions.append(transaction)

        except (ValueError, TypeError):
            # Skip rows with conversion issues
            continue

    return parsed_transactions
transactions = parse_transactions(raw_lines)




"""Task 1.3: Data Validation and Filtering
 Validates transactions and applies optional filters

    Parameters:
    - transactions: list of transaction dictionaries
    - region: filter by specific region (optional)
    - min_amount: minimum transaction amount (Quantity * UnitPrice) (optional)
    - max_amount: maximum transaction amount (optional)
    
     Returns: tuple (valid_transactions, invalid_count, filter_summary)"""


def validate_and_filter(transactions, region=None, min_amount=None, max_amount=None):
   
    required_fields = {
        'TransactionID', 'Date', 'ProductID', 'ProductName',
        'Quantity', 'UnitPrice', 'CustomerID', 'Region'
    }

    total_input = len(transactions)
    valid_transactions = []
    invalid_count = 0

    # Validation 
    for tx in transactions:
        # Check required fields
        if not required_fields.issubset(tx.keys()):
            invalid_count += 1
            continue

        # Field-level validation
        try:
            if (
                int(tx['Quantity']) <= 0 or
                float(tx['UnitPrice']) <= 0 or
                not tx['TransactionID'].startswith('T') or
                not tx['ProductID'].startswith('P') or
                not tx['CustomerID'].startswith('C') or
                not tx['Region']
            ):
                invalid_count += 1
                continue
        except (ValueError, TypeError):
            invalid_count += 1
            continue

        valid_transactions.append(tx)

    # Display available regions 
    available_regions = sorted({tx['Region'] for tx in valid_transactions})
    print(f"Available Regions: {available_regions}")

    # Display transaction amount range 
    amounts = [
        int(tx['Quantity']) * float(tx['UnitPrice'])
        for tx in valid_transactions
    ]
    if amounts:
        print(f"Transaction Amount Range: {min(amounts)} - {max(amounts)}")

    filtered_by_region = 0
    filtered_by_amount = 0

    current = valid_transactions
    print(f"Records after validation: {len(valid_transactions)} record (invalid: {invalid_count})")

    # Region Filter 
    if region:
        before_count = len(valid_transactions)
        valid_transactions = [
            tx for tx in valid_transactions
            if tx['Region'] == region
        ]
        filtered_by_region = before_count - len(valid_transactions)
        print(f"Records after region filter ({region}): {len(valid_transactions)}")

    # Amount Filter 
    if min_amount is not None or max_amount is not None:
        before_count = len(valid_transactions)

        def amount_in_range(tx):
            amount = int(tx['Quantity']) * float(tx['UnitPrice'])
            if min_amount is not None and amount < min_amount:
                return False
            if max_amount is not None and amount > max_amount:
                return False
            return True

        valid_transactions = [
            tx for tx in valid_transactions if amount_in_range(tx)
        ]

        filtered_by_amount = before_count - len(valid_transactions)
        print(f"Records after amount filter: {len(valid_transactions)}")

    filter_summary = {
        'total_input': total_input,
        'invalid': invalid_count,
        'filtered_by_region': filtered_by_region,
        'filtered_by_amount': filtered_by_amount,
        'final_count': len(valid_transactions)
    }

    return valid_transactions, invalid_count, filter_summary
valid_transactions, invalid_count, summary = validate_and_filter(parse_transactions(raw_lines))