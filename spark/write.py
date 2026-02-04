"""
Phase 5: Output Layer for PySpark Pipeline

Reads metrics from staging Parquet and writes to:
1. PostgreSQL (regional_sales_metrics) for BI/dashboards
2. Parquet (data/gold/regional_metrics) for scalable storage
"""
import os
from pyspark.sql import SparkSession

# Configurable via env vars
JDBC_URL = os.getenv("JDBC_URL", "jdbc:postgresql://localhost:5432/postgres")
DB_USER = os.getenv("PG_USER", "postgres")
DB_PASSWORD = os.getenv("PG_PASSWORD", "postgres")
STAGING_DIR = os.getenv("STAGING_DIR", "data/staging")
GOLD_DIR = os.getenv("GOLD_DIR", "data/gold")

METRICS_PATH = os.path.join(STAGING_DIR, "metrics_parquet")
POSTGRES_TABLE = "regional_sales_metrics"
PARQUET_OUTPUT_PATH = os.path.join(GOLD_DIR, "regional_metrics")


def run_write(spark: SparkSession) -> None:
    """Load metrics from staging, write to PostgreSQL and Parquet."""
    metrics_df = spark.read.parquet(METRICS_PATH)

    # Write to PostgreSQL
    metrics_df.write.format("jdbc").option("url", JDBC_URL).option(
        "driver", "org.postgresql.Driver"
    ).option("dbtable", POSTGRES_TABLE).option("user", DB_USER).option(
        "password", DB_PASSWORD
    ).mode("overwrite").save()
    print(f"[INFO] Written metrics to PostgreSQL table '{POSTGRES_TABLE}'")

    # Write to Parquet (partitioned by region)
    metrics_df.write.mode("overwrite").partitionBy("region").parquet(
        PARQUET_OUTPUT_PATH
    )
    print(f"[INFO] Written metrics to Parquet at '{PARQUET_OUTPUT_PATH}'")


if __name__ == "__main__":
    spark = SparkSession.builder.appName("WriteMetrics").getOrCreate()
    run_write(spark)
    spark.stop()
    print("[INFO] Write complete. Pipeline done.")
