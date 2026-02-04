"""
Run the full ETL pipeline: ingest -> transform -> write.

Usage:
    spark-submit --packages org.postgresql:postgresql:42.6.0 run_pipeline.py

Or with environment overrides:
    set JDBC_URL=jdbc:postgresql://host:5432/db
    set PG_USER=user
    set PG_PASSWORD=pass
    spark-submit --packages org.postgresql:postgresql:42.6.0 run_pipeline.py
"""
# Workaround for PySpark + Python 3.12+ on Windows (socketserver.UnixStreamServer missing)
import sys
if sys.platform == "win32":
    import socketserver
    if not hasattr(socketserver, "UnixStreamServer"):
        socketserver.UnixStreamServer = type("UnixStreamServer", (), {})
    if not hasattr(socketserver, "UnixDatagramServer"):
        socketserver.UnixDatagramServer = type("UnixDatagramServer", (), {})

from pyspark.sql import SparkSession

from ingest import run_ingest
from transform import run_transform
from write import run_write


def main() -> None:
    spark = SparkSession.builder.appName("PySparkPostgresPipeline").getOrCreate()

    print("[INFO] Starting pipeline: ingest -> transform -> write")
    run_ingest(spark)
    run_transform(spark)
    run_write(spark)

    spark.stop()
    print("[INFO] Pipeline complete.")


if __name__ == "__main__":
    main()
