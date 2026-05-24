"""
Config =>
    dbt-core-env\Lib\site-packages\dbt\adapters\databricks\python_models\python_config.py

dict.update() => overwrites existing keys and adds new keys in dictionary. [VVM]


========================== [Fix-1] =====================================
dbt-core-env\Lib\site-packages\databricks\sdk\service\jobs.py
Line: 8615 [I need to modify library code.]

if tasks is not None:
    # Below line works, when it receives Task object in tasks list, but it doesn't work for dict in tasks list.
    # The issue is internal code doesn't convert dict to Task object, it directly try to call as_dict() method on dict.
    body["tasks"] = [v.as_dict() for v in tasks]

    # Below 2 line works, when it receives dict instead of Task object in tasks list.
    body["tasks"] = [Task.from_dict(v).as_dict() for v in tasks] # Solution-1
    body["tasks"] = [v for v in tasks] # Solution-2
"""


def model(dbt, session):
    dbt.config(
        materialized="table",
        submission_method="workflow_job",
        environment_key= "my_serverless_env",
        python_job_config={
            "name": "dbt_my_python_model3"
        },
        job_cluster_config={} # keep it empty for serverless
    )

    df = dbt.ref("bronze_customer")
    return df