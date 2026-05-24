SELECT
    *
FROM
    {{ source('source_for_dbt_raw', 'customer') }}