
from databricks.connect import DatabricksSession

# Create a Spark session connected to Databricks serverless compute.
spark = DatabricksSession.builder.serverless().getOrCreate()

# Run a small Spark computation remotely.
numbers = spark.range(1, 6)

print("Connected to Databricks!")
print("Execution results:")

numbers.show()

print("Spark version:", spark.version)
