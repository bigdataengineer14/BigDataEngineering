
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from pyspark.sql.functions import col

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

df=spark.read.format("csv").option("header", "True").load("s3://comany-data-july19/customers.csv")
filtered_df=df.filter("status ='ACTIVE'") 
filtered_df2=df.filter(col("status") =="ACTIVE") 

filtered_df.write.mode("overwrite").save("s3://comany-data-july19/output/")
filtered_df2.write.save("s3://comany-data-july19/output2/")
