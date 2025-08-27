from pyspark.sql import SparkSession

# Create Spark session
spark = SparkSession.builder.appName("PySparkDemo").getOrCreate()

# Create DataFrame
df = spark.range(10).toDF("number")

# Show data
df.show()