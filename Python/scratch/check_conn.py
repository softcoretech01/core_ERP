import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

db_user = os.getenv('DB_USER')
db_password = os.getenv('DB_PASSWORD')
db_host = os.getenv('DB_HOST')
db_port = os.getenv('DB_PORT')
db_name = os.getenv('DB_NAME_FINANCE')

print(f"Connecting to {db_host}:{db_port} as {db_user}...")
try:
    conn = mysql.connector.connect(
        host=db_host,
        port=int(db_port),
        user=db_user,
        password=db_password,
        database=db_name
    )
    cursor = conn.cursor()
    cursor.execute("SELECT DATABASE()")
    row = cursor.fetchone()
    print("Success! Database name:", row)
    cursor.close()
    conn.close()
except Exception as e:
    print("Connection failed:", e)
