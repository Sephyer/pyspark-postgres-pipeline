"""
Phase 1: Ingest Layer for PySpark Pipeline

Reads orders and customers from PostgreSQL via JDBC and writes to staging Parquet.
"""
import os
from pyspark.sql import SparkSession

# Configurable via env vars
JDBC_URL = os.getenv("JDBC_URL", "jdbc:postgresql://localhost:5432/postgres")
DB_USER = os.getenv("PG_USER", "postgres")
DB_PASSWORD = os.getenv("PG_PASSWORD", "postgres")
STAGING_DIR = os.getenv("STAGING_DIR", "data/staging")


def run_ingest(spark: SparkSession) -> None:
    """Read orders and customers from PostgreSQL, write to staging Parquet."""
    # Read orders (partitioned for parallel load)
    orders_df = (
        spark.read.format("jdbc")
        .option("url", JDBC_URL)
        .option("driver", "org.postgresql.Driver")
        .option("dbtable", "orders")
        .option("user", DB_USER)
        .option("password", DB_PASSWORD)
        .option("partitionColumn", "order_id")
        .option("lowerBound", 1)
        .option("upperBound", 100000)
        .option("numPartitions", 8)
        .load()
    )

    # Read customers (small table, no partitioning)
    customers_df = (
        spark.read.format("jdbc")
        .option("url", JDBC_URL)
        .option("driver", "org.postgresql.Driver")
        .option("dbtable", "customers")
        .option("user", DB_USER)
        .option("password", DB_PASSWORD)
        .load()
    )

    orders_path = os.path.join(STAGING_DIR, "orders_parquet")
    customers_path = os.path.join(STAGING_DIR, "customers_parquet")

    orders_df.write.mode("overwrite").parquet(orders_path)
    customers_df.write.mode("overwrite").parquet(customers_path)

    print(f"[INFO] Ingested orders to {orders_path}")
    print(f"[INFO] Ingested customers to {customers_path}")


if __name__ == "__main__":
    spark = SparkSession.builder.appName("PostgresIngest").getOrCreate()
    run_ingest(spark)
    spark.stop()
    print("[INFO] Ingest complete.")
