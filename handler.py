import sys
from datetime import datetime
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
import re
import os  

args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)


DB_HOST = ""
DB_USER = ""
DB_PASS = ""
DB_TABLE = ""
S3_PATH = ""


current_date_time_with_seconds = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

custom_query_join = """
SELECT a.* from xxxxxx a
"""

connection_mysql_options_join = {
    "url": DB_HOST,
    "dbtable": DB_TABLE,
    "user": DB_USER,
    "password": DB_PASS,
    "sampleQuery": custom_query_join
}

Join_node = glueContext.create_dynamic_frame.from_options(
    connection_type="mysql",
    connection_options=connection_mysql_options_join,
    transformation_ctx="Join_node"
)

join_df = Join_node.toDF()

join_df = join_df.coalesce(1)

output_path = f"{S3_PATH}/from={current_date_time_with_seconds}"

join_df.write.format("csv").option("header", "true").mode("overwrite").save(output_path)

job.commit()