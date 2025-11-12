"""
Section A - Question 1: CSV Processing with Pandas
Task: Process CSV data, calculate total per customer, find top 5 spenders, handle large datasets
"""

import pandas as pd
import numpy as np
from typing import Optional

def process_transactions_csv(file_path: str, chunk_size: Optional[int] = None):
    """
    Process transaction CSV and calculate total spending per customer.
    Handles large datasets using chunking.
    """
    if chunk_size:
        # For large files, process in chunks
        chunks = []
        for chunk in pd.read_csv(file_path, chunksize=chunk_size):
            chunk_total = chunk.groupby('customer_id')['amount'].sum().reset_index()
            chunk_total.columns = ['customer_id', 'total_spending']
            chunks.append(chunk_total)
        
        # Combine all chunks
        result = pd.concat(chunks, ignore_index=True)
        result = result.groupby('customer_id')['total_spending'].sum().reset_index()
    else:
        # For small files, load entirely
        df = pd.read_csv(file_path)
        result = df.groupby('customer_id')['amount'].sum().reset_index()
        result.columns = ['customer_id', 'total_spending']
    
    return result

def get_top_5_spenders(customer_totals: pd.DataFrame):
    """Get top 5 customers by total spending."""
    top_5 = customer_totals.nlargest(5, 'total_spending')
    return top_5

def main():
    # Example usage with sample data
    # In real scenario, this would read from actual CSV file
    
    # Creating sample data for demonstration
    np.random.seed(42)
    n_transactions = 10000
    sample_data = {
        'transaction_id': range(1, n_transactions + 1),
        'customer_id': np.random.randint(1, 501, n_transactions),
        'amount': np.random.uniform(10, 5000, n_transactions),
        'date': pd.date_range('2024-01-01', periods=n_transactions, freq='H')
    }
    
    df = pd.DataFrame(sample_data)
    df.to_csv('transactions.csv', index=False)
    print("Sample transactions.csv created")
    
    # Processing the CSV
    print("\nProcessing transactions...")
    customer_totals = process_transactions_csv('transactions.csv')
    
    print(f"\nTotal customers: {len(customer_totals)}")
    print(f"Total transactions processed: {len(df)}")
    
    # to Get top 5 spenders
    top_5 = get_top_5_spenders(customer_totals)
    
    print("\nTop 5 Spenders:")
    print(top_5.to_string(index=False))
    
    # For large files, use chunking
    print("\n\nFor large files, use chunking:")
    print("customer_totals = process_transactions_csv('large_transactions.csv', chunk_size=100000)")

if __name__ == "__main__":
    main()

