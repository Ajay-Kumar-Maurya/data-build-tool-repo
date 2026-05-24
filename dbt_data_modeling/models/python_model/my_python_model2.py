import holidays
import pyspark.sql.types as T
import pyspark.sql.functions as F


@F.udf(returnType=T.BooleanType())
def is_holiday(date_col):
    french_holidays = holidays.France()
    is_holiday = (date_col in french_holidays)
    return is_holiday

#  When you want to use 3rd party pip library and run the model without creating workflow job.
def model(dbt, session):
    dbt.config(
        materialized = "table",
        submission_method="serverless_cluster",
        environments= "my_serverless_env"
    )

    orders_df = dbt.ref("bronze_order")
    orders_df = orders_df.withColumn("is_holiday", is_holiday(orders_df["order_date"]))

    return orders_df