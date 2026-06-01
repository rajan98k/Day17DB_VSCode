import os
from databricks.connect import DatabricksSession

spark = DatabricksSession.builder \
    .host("https://adb-7405615239744079.19.azuredatabricks.net") \
    .token(os.environ["DATABRICKS_TOKEN"]) \
    .clusterId("0518-113015-mj1zhs74") \
    .getOrCreate()

df = spark.range(10).toDF("id")
result = df.select("wrong_column_name")  # breakpoint here
result.show()
