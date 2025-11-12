"""
Section A - Question 2: Flatten Nested JSON into Normalized DataFrame
Task: Flatten nested JSON structure containing customer, account type, and balance information
"""

import pandas as pd
import json
from typing import List, Dict, Any

def flatten_nested_json(json_data: List[Dict[str, Any]]) -> pd.DataFrame:
    """
    Flatten nested JSON into normalized DataFrame.
    Handles customer and accounts nested structure.
    """
    flattened_records = []
    
    for customer_record in json_data:
        customer_id = customer_record['customer']['id']
        customer_name = customer_record['customer']['name']
        
        # Handle multiple accounts per customer
        accounts = customer_record.get('accounts', [])
        
        if not accounts:
            # If no accounts, still create a record with null account info
            flattened_records.append({
                'customer_id': customer_id,
                'customer_name': customer_name,
                'account_type': None,
                'balance': None
            })
        else:
            # Create one row per account
            for account in accounts:
                flattened_records.append({
                    'customer_id': customer_id,
                    'customer_name': customer_name,
                    'account_type': account.get('account_type'),
                    'balance': account.get('balance')
                })
    
    df = pd.DataFrame(flattened_records)
    return df

def process_json_file(file_path: str) -> pd.DataFrame:
    """Read JSON file and flatten it."""
    with open(file_path, 'r') as f:
        json_data = json.load(f)
    
    return flatten_nested_json(json_data)

def main():
    # Sample nested JSON data
    sample_json = [
        {
            "customer": {
                "id": 1,
                "name": "John Doe"
            },
            "accounts": [
                {
                    "account_type": "Savings",
                    "balance": 5000.50
                },
                {
                    "account_type": "Checking",
                    "balance": 2500.75
                }
            ]
        },
        {
            "customer": {
                "id": 2,
                "name": "Jane Smith"
            },
            "accounts": [
                {
                    "account_type": "Savings",
                    "balance": 10000.00
                },
                {
                    "account_type": "Checking",
                    "balance": 1500.25
                },
                {
                    "account_type": "Investment",
                    "balance": 50000.00
                }
            ]
        },
        {
            "customer": {
                "id": 3,
                "name": "Bob Johnson"
            },
            "accounts": []
        }
    ]
    
    # Save sample JSON to file
    with open('customer_accounts.json', 'w') as f:
        json.dump(sample_json, f, indent=2)
    print("Sample customer_accounts.json created")
    
    # Flatten the JSON
    print("\nFlattening nested JSON...")
    df = flatten_nested_json(sample_json)
    
    print("\nNormalized DataFrame:")
    print(df.to_string(index=False))
    
    print(f"\nDataFrame shape: {df.shape}")
    print(f"\nDataFrame info:")
    print(df.info())
    
    # Alternative: Process from file
    print("\n\nTo process from file:")
    print("df = process_json_file('customer_accounts.json')")

if __name__ == "__main__":
    main()

