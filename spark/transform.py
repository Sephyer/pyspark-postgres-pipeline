"""
Phase 3: Transform Layer for PySpark Pipeline

Reads orders and customers from staging Parquet, joins on customer_id,
aggregates by region to produce regional sales metrics.
"""
import os
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

# Configurable paths (override via env vars)
STAGING_DIR = os.getenv("STAGING_DIR", "data/staging")
ORDERS_PATH = os.path.join(STAGING_DIR, "orders_parquet")
CUSTOMERS_PATH = os.path.join(STAGING_DIR, "customers_parquet")
METRICS_PATH = os.path.join(STAGING_DIR, "metrics_parquet")


def run_transform(spark: SparkSession):
    """Load staged data, join, aggregate by region, return metrics DataFrame."""
    orders_df = spark.read.parquet(ORDERS_PATH)
    customers_df = spark.read.parquet(CUSTOMERS_PATH)

    joined = orders_df.join(customers_df, on="customer_id", how="inner")

    metrics_df = joined.groupBy("region").agg(
        F.sum("amount").alias("total_sales"),
        F.count("order_id").alias("order_count"),
        F.avg("amount").alias("avg_order_amount"),
    )

    metrics_df.write.mode("overwrite").parquet(METRICS_PATH)
    print(f"[INFO] Written metrics to {METRICS_PATH}")

    return metrics_df


if __name__ == "__main__":
    spark = SparkSession.builder.appName("TransformMetrics").getOrCreate()
    run_transform(spark)
    spark.stop()
    print("[INFO] Transform complete.")
