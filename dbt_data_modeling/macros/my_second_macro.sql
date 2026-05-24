{#- This macro demonstrates how to read environment variables in DBT-Core. -#}


{% macro my_env_macro() %}
    {{ log('my_first_env_variable: ' ~ env_var('MY_FIRST_ENV_VARIABLE'), info=True) }}
    {{ log('my_second_env_variable: ' ~ env_var('MY_SECOND_ENV_VARIABLE'), info=True) }}

    {# These are secret environment variables. These are only allowed in profile.yml and package.yml #}
    {# Environment Variables with DBT_ENV_SECRET_ prefix are treated as secrets #}
    {{ log('DBT_ENV_SECRET_API_KEY: ' ~ env_var('DBT_ENV_SECRET_API_KEY'), info=True) }}
    {{ log('DBT_ENV_SECRET_PASSWORD: ' ~ env_var('DBT_ENV_SECRET_PASSWORD'), info=True) }}
{% endmacro %}