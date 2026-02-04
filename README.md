# PySpark PostgreSQL Pipeline

An ETL pipeline that ingests order and customer data from PostgreSQL, transforms it into regional sales metrics, and writes results to PostgreSQL (for BI/dashboards) and Parquet (for scalable storage).

## Pipeline Flow

```
PostgreSQL (orders, customers)  →  ingest.py  →  transform.py  →  write.py  →  PostgreSQL + Parquet
```

| Stage | Script | Description |
|-------|--------|-------------|
| **Ingest** | `spark/ingest.py` | Reads `orders` and `customers` from PostgreSQL, writes to staging Parquet |
| **Transform** | `spark/transform.py` | Aggregates raw data into regional sales metrics |
| **Write** | `spark/write.py` | Outputs metrics to PostgreSQL (`regional_sales_metrics`) and Parquet (`data/gold/regional_metrics`) |

## Project Structure

```
pysparkPostgressPipeline/
├── docker/
│   ├── docker-compose.yml    # PostgreSQL + services (configure as needed)
│   ├── Dockerfile            # PySpark + Spark 3.5.0 runtime
│   └── init.sql              # DB initialization SQL
├── spark/
│   ├── ingest.py             # Read orders from PostgreSQL
│   ├── transform.py          # Transform to regional metrics
│   ├── write.py              # Write to PostgreSQL and Parquet
│   ├── run_pipeline.py       # Run full pipeline (ingest → transform → write)
│   └── test_pysaprk.py       # Basic PySpark sanity check
├── Sql/
│   ├── create_tables.sql     # Schema: customers, orders
│   └── analytics_queries.sql # Analytics queries (extend as needed)
└── README.md
```

## Prerequisites

- **Python 3.10 or 3.11** (3.12+ has compatibility issues on Windows)
- **Apache Spark** (via PySpark)
- **PostgreSQL** (for source/target DB)
- **PostgreSQL JDBC driver** (pulled via `--packages`)
- **Windows only**: Run `.\scripts\setup_winutils.ps1` once to download winutils.exe for HADOOP_HOME

## Quick Start

### 1. Install Dependencies

```bash
pip install pyspark
```

### 2. Start PostgreSQL (Docker)

From the project root:

```bash
cd docker
docker-compose up -d
```

This starts PostgreSQL on `localhost:5432` with schema and sample data from `init.sql`.

### 3. Test PySpark (optional)

```bash
python spark/test_pysaprk.py
```

### 4. Run the Full Pipeline

```bash
cd spark
spark-submit --packages org.postgresql:postgresql:42.6.0 run_pipeline.py
```

This runs ingest → transform → write in sequence. Or run stages individually:

```bash
spark-submit --packages org.postgresql:postgresql:42.6.0 ingest.py
spark-submit --packages org.postgresql:postgresql:42.6.0 transform.py
spark-submit --packages org.postgresql:postgresql:42.6.0 write.py
```

## Docker

- **docker-compose.yml** – Starts PostgreSQL 15 with init schema and sample data.
- **Dockerfile** – PySpark + Spark 3.5.0 runtime (for running the pipeline in a container).
- **init.sql** – Schema (`customers`, `orders`, `regional_sales_metrics`) and seed data.

Start PostgreSQL: `docker-compose -f docker/docker-compose.yml up -d`

## Configuration

| Setting | Default | Description |
|---------|---------|-------------|
| `jdbc_url` | `jdbc:postgresql://localhost:5432/postgres` | PostgreSQL connection URL |
| `user` | `postgres` | Database user |
| `password` | `postgres` | Database password |
| `lowerBound` / `upperBound` | 1 / 100000 | Range for `order_id` partitioning in ingest |
| `numPartitions` | 8 | Parallel read partitions |

Override via environment variables: `JDBC_URL`, `PG_USER`, `PG_PASSWORD`, `STAGING_DIR`, `GOLD_DIR`.

## Output

- **PostgreSQL**: Table `regional_sales_metrics` (for BI tools / dashboards)
- **Parquet**: `data/gold/regional_metrics/` partitioned by `region` for scalable storage and reprocessing

## License

MIT (or your preferred license)
