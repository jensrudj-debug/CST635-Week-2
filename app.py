import psycopg2
import pandas as pd

try:
    # Connect to PostgreSQL
    conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="testdb",
    user="postgres",
    password="postgres"
)

    cur = conn.cursor()

    # Read CSV file
    df = pd.read_csv("data.csv")
    print("CSV Data:")
    print(df)

    # Insert data
    for _, row in df.iterrows():
        cur.execute(
            "INSERT INTO testtable (first_name, last_name, address) VALUES (%s, %s, %s)",
            (row["First Name"], row["Last Name"], row["Address"])
        )

    conn.commit()

    print("Data inserted successfully!")

except Exception as e:
    print("Error:", e)

finally:
    if 'cur' in locals():
        cur.close()
    if 'conn' in locals():
        conn.close()