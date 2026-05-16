import pandas as pd

from connection import get_snowflake_connection

# Read CSV
df = pd.read_csv(
    r"C:\Users\iamha\Downloads\hospitals.csv"
)

#print(df.head())

# Snowflake Connection
conn = get_snowflake_connection()

cursor = conn.cursor()

# Insert Data
for _, row in df.iterrows():

    cursor.execute(
        """
        INSERT INTO hospitals
        (id, name, city, emergency)
        VALUES (%s, %s, %s, %s)
        """,
        (
            int(row["id"]),
            str(row["name"]),
            str(row["city"]),
            bool(row["emergency"])
        )
    )

print("Hospital Data Uploaded Successfully")

conn.close()