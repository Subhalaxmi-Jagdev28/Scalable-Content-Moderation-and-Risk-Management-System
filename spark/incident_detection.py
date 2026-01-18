from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when

import json

spark = SparkSession.builder \
    .appName("IncidentResponseAutomation") \
    .getOrCreate()

# Load thresholds
with open("config/alert_thresholds.json") as f:
    thresholds = json.load(f)

# Load metrics
df = spark.read.csv("data/system_metrics.csv", header=True, inferSchema=True)

# Detect incidents
incident_df = df.withColumn(
    "incident",
    when(col("cpu_usage") > thresholds["cpu_threshold"], "High CPU")
    .when(col("memory_usage") > thresholds["memory_threshold"], "High Memory")
    .when(col("disk_usage") > thresholds["disk_threshold"], "High Disk")
    .otherwise("Normal")
)

# Filter incidents
alerts_df = incident_df.filter(col("incident") != "Normal")

alerts_df.show(truncate=False)

# Save incident report
alerts_df.write.mode("overwrite").csv("incident_data/alerts_report")

spark.stop()
