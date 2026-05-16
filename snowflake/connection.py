import snowflake.connector

def get_snowflake_connection():

    conn = snowflake.connector.connect(
        user="HARSHA",
        password="Harshavardhan$74",
        account="HSOAUEK-CQ04596",
        warehouse="COMPUTE_WH",
        database="MEDICAL_DB",
        schema="PUBLIC"
    )

    return conn