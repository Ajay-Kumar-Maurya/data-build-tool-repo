{{
  config(
    materialized = 'view',
    )
}}

SELECT
    *
FROM
    {{ ref('temp_table2') }}


