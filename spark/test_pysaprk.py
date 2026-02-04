from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()
spark.range(5).show()
spark.stop()
