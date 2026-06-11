from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *

spark = SparkSession.builder \
    .appName("Attendance Analytics") \
    .getOrCreate()

df = spark.read.csv(
    "attendance_data.csv",
    header=True,
    inferSchema=True
)

# =====================
# 1. Total per Gedung
# =====================

attendance_total = df.groupBy("building") \
    .agg(sum("attendance_count").alias("total_students"))

attendance_total.show()

# =====================
# 2. Tren per 20 Menit
# =====================

attendance_time = df.withColumn(
    "minute_group",
    floor(minute("timestamp") / 20) * 20
)

attendance_time = attendance_time.groupBy(
    "building",
    "minute_group"
).agg(
    avg("attendance_count").alias("avg_attendance")
)

attendance_time.show()

# =====================
# 3. Dataset ML
# =====================

ml_attendance = df.withColumn(
    "hour",
    hour("timestamp")
).select(
    "hour",
    "attendance_count"
)

ml_attendance.show()

# =====================
# Save Parquet
# =====================

attendance_total.write.mode("overwrite") \
    .parquet("output/attendance_total")

attendance_time.write.mode("overwrite") \
    .parquet("output/attendance_time")

ml_attendance.write.mode("overwrite") \
    .parquet("output/ml_attendance")

print("Parquet berhasil dibuat")