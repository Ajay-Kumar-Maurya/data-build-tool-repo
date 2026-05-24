def model(dbt, session):
    dbt.config(
        materialized = "table",
        submission_method="serverless_cluster"
    )

    orders_df = dbt.ref("bronze_order")
    return orders_df