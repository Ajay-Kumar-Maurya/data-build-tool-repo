"""
Config =>
    dbt-core-env\Lib\site-packages\dbt\adapters\databricks\python_models\python_config.py

Root cause of issue => [Solution-2]
data-build-tool\dbt-core-env\Lib\site-packages\dbt\adapters\databricks\api_client.py

_convert_job_spec_for_create() method => [Line: 811]
    This method should convert the dict to Task object.
    But it simply updates the dict body and doesn't convert the dict to Task object.

[Line: 811] :- This is the main reason why dict is not being converted to Task object.
dbt-core-env\Lib\site-packages\dbt\adapters\databricks\api_client.py

How to fix =>
    See Screenshot uploaded in this directory.
"""

def model(dbt, session):
    dbt.config(
        materialized="table",
        submission_method="workflow_job",
        environment_key= "my_serverless_env",
        python_job_config={
            "name": "dbt_my_python_model5",
            "additional_task_settings": {
                "task_key": "my_task",
            }
        },
        job_cluster_config={} # keep it empty for serverless
    )

    df = dbt.ref("bronze_customer")
    return df