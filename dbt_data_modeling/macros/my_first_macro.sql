{# This macro demonstrates how to read variables in DBT-Core. #}

{% macro my_log_macro() %}
    {{ log('my_first_variable: ' ~ var('my_first_variable'), info=True) }}
    {{ log('my_second_variable: ' ~ var('my_second_variable'), info=True) }}
    {{ log('my_third_variable: ' ~ var('my_third_variable'), info=True) }}
{% endmacro %}