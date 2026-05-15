import psycopg2

connection = psycopg2.connect(

    host="localhost",
    database="medical_platform",
    user="postgres",
    password="admin123"

)

cursor = connection.cursor()

with open(
    r"C:\Users\iamha\Downloads\india_hospitals_20k.sql",
    "r",
    encoding="utf-8"
) as file:

    sql_script = file.read()

cursor.execute(sql_script)

connection.commit()

cursor.close()
connection.close()

print("SQL data imported successfully!")