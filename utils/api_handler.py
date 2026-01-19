"""Part 3: API Integration

Task 3.1: Fetch Product Details
a) Fetches all products from DummyJSON API

    Returns: list of product dictionaries"""

import requests

def fetch_external_catalog():
    url ='https://dummyjson.com/products'
    
    # Make GET request to fetch product data
    try:
        response = requests.get(url)
        response.raise_for_status() 
        
        data = response.json()
        products = data.get('products', [])
        
        print(f"Fetched {len(products)} products from external API.")
        return products

    # Handle request errors
    except requests.exceptions.RequestException as e:
        print(f"Error fetching API data: {e}")
        return []




"""b) Creates a mapping of product IDs to product info

    Parameters: api_products from fetch_all_products()

    Returns: dictionary mapping product IDs to info"""

def create_product_mapping(api_products):
  
    if not api_products:
        return {}

    # Create mapping dictionary
    mapping = {}

    # Populate mapping
    for product in api_products:
        try:
            # Extract the ID to use as the key
            prod_id = product.get('id')
            
            if prod_id is not None:
                # Map ID to a dictionary containing title, category, brand, and rating
                mapping[prod_id] = {
                    'title':    product.get('title'),
                    'category': product.get('category'),
                    'brand':    product.get('brand'),
                    'rating':   product.get('rating')
                }
        except (AttributeError, TypeError):
            # Skip if product entry is malformed
            continue

    return mapping




"""Task 3.2: Enrich Sales Data
Enriches transaction data with API product information

    Parameters:
    - transactions: list of transaction dictionaries
    - product_mapping: dictionary from create_product_mapping()

    Returns: list of enriched transaction dictionaries"""

import os

def enrich_sales_data(transactions, product_mapping):
   
    # Enrich each transaction with API data
    enriched_transactions = []

    # Iterate through transactions
    for txn in transactions:
        enriched_tx = txn.copy()

        # Default API fields
        enriched_tx['API_Category'] = None
        enriched_tx['API_Brand'] = None
        enriched_tx['API_Rating'] = None
        enriched_tx['API_Match'] = False

        try:
            # Extract numeric ID from ProductID (P101 → 101)
            product_id = txn.get('ProductID', '')
            numeric_id = int(''.join(filter(str.isdigit, product_id)))

            # Match with product_mapping
            if numeric_id in product_mapping:
                api_data = product_mapping[numeric_id]
                
                # Add API data to transaction
                enriched_tx['API_Category'] = api_data.get('category')
                enriched_tx['API_Brand'] = api_data.get('brand')
                enriched_tx['API_Rating'] = api_data.get('rating')
                enriched_tx['API_Match'] = True

        except Exception:
            # Ignore errors during enrichment
            pass

        enriched_transactions.append(enriched_tx)

    # Save enriched data to file
    save_enriched_data(enriched_transactions)

    return enriched_transactions




"""Helper function
Saves enriched transactions back to file"""

def save_enriched_data(enriched_transactions, filename='data/enriched_sales_data.txt'):
   
    # Ensure output directory exists
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    # Define headers for enriched data
    headers = [
        'TransactionID', 'Date', 'ProductID', 'ProductName',
        'Quantity', 'UnitPrice', 'CustomerID', 'Region',
        'API_Category', 'API_Brand', 'API_Rating', 'API_Match'
    ]

    # Write enriched data to file
    with open(filename, 'w', encoding='utf-8') as file:
        # Write header
        file.write('|'.join(headers) + '\n')

        # Write rows
        for tx in enriched_transactions:
            row = []
            for field in headers:
                value = tx.get(field)
                row.append('' if value is None else str(value))
            file.write('|'.join(row) + '\n')

