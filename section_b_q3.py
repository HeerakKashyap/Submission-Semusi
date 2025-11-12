"""
Section B - Question 3: PySpark ETL Logic
Task: Join customers and transactions datasets, filter transactions > 5000,
      aggregate by customer segment, write partitioned Parquet files
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum as spark_sum, count
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType

def create_spark_session():
    """Create Spark session with appropriate configurations."""
    spark = SparkSession.builder \
        .appName("CustomerTransactionETL") \
        .config("spark.sql.adaptive.enabled", "true") \
        .config("spark.sql.adaptive.coalescePartitions.enabled", "true") \
        .getOrCreate()
    return spark

def load_customers(spark, file_path: str):
    """Load customers dataset with schema: customer_id, customer_name, segment"""
    schema = StructType([
        StructField("customer_id", IntegerType(), True),
        StructField("customer_name", StringType(), True),
        StructField("segment", StringType(), True)
    ])
    
    df = spark.read.csv(file_path, header=True, schema=schema)
    return df

def load_transactions(spark, file_path: str):
    """Load transactions dataset"""
    schema = StructType([
        StructField("transaction_id", IntegerType(), True),
        StructField("customer_id", IntegerType(), True),
        StructField("amount", DoubleType(), True),
        StructField("transaction_date", StringType(), True)
    ])
    
    df = spark.read.csv(file_path, header=True, schema=schema)
    return df

def process_etl(spark, customers_path: str, transactions_path: str, output_path: str):
    """
    ETL process:
    1. Join customers and transactions
    2. Filter amount > 5000
    3. Aggregate by segment
    4. Write partitioned parquet
    """
    # Load datasets
    print("Loading customers dataset...")
    customers_df = load_customers(spark, customers_path)
    
    print("Loading transactions dataset...")
    transactions_df = load_transactions(spark, transactions_path)
    
    # Join customers and transactions
    print("Joining customers and transactions...")
    joined_df = customers_df.join(
        transactions_df,
        on="customer_id",
        how="inner"
    )
    
    # Filter transactions with amount > 5000
    print("Filtering transactions with amount > 5000...")
    filtered_df = joined_df.filter(col("amount") > 5000)
    
    # Aggregate by segment
    print("Aggregating by customer segment...")
    aggregated_df = filtered_df.groupBy("segment").agg(
        spark_sum("amount").alias("total_amount"),
        count("transaction_id").alias("transaction_count"),
        count("customer_id").alias("unique_customers")
    )
    
    # Show aggregated results
    print("\nAggregated results by segment:")
    aggregated_df.show(truncate=False)
    
    # Write partitioned Parquet files
    # Partition by segment for better query performance
    print(f"\nWriting partitioned Parquet files to {output_path}...")
    aggregated_df.write \
        .mode("overwrite") \
        .partitionBy("segment") \
        .parquet(output_path)
    
    print("ETL process completed successfully!")
    
    return aggregated_df

def main():
    # Create Spark session
    spark = create_spark_session()
    
    # File paths
    customers_path = "customers.csv"
    transactions_path = "transactions.csv"
    output_path = "output/segment_aggregates"
    
    # Run ETL process
    result_df = process_etl(
        spark,
        customers_path,
        transactions_path,
        output_path
    )
    
    # Verify output
    print("\nVerifying output...")
    verify_df = spark.read.parquet(output_path)
    verify_df.show(truncate=False)
    
    spark.stop()

if __name__ == "__main__":
    # Note: This script requires Spark to be installed and configured
    # Run with: spark-submit section_b_q3.py
    print("PySpark ETL Script")
    print("Make sure Spark is installed and configured before running")
    print("Run with: spark-submit section_b_q3.py")

