import pandas as pd
import mysql.connector

# Read CSV
df = pd.read_csv("superstore_clean.csv")

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="MyTemp123!",
    database="sales_dashboard"
)

cursor = conn.cursor()

for _, row in df.iterrows():
    sql = """
    INSERT INTO sales_data
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,
            %s,%s,%s,%s,%s,%s,%s,%s,%s,%s,
            %s,%s,%s,%s,%s,%s)
    """

    cursor.execute(sql, tuple(row))

conn.commit()

print("Import completed!")

cursor.close()
conn.close()