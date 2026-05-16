from fastapi import APIRouter

from snowflake.connection import (
    get_snowflake_connection
)

router = APIRouter()

@router.get("/analytics/hospitals")
def hospital_analytics():

    conn = get_snowflake_connection()

    cursor = conn.cursor()

    cursor.execute("""
    SELECT city, COUNT(*) AS total
    FROM hospitals
    GROUP BY city
    ORDER BY total DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return {
        "analytics": data
    }