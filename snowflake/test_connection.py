from connection import get_snowflake_connection

conn = get_snowflake_connection()

print("Snowflake Connected Successfully")

conn.close()