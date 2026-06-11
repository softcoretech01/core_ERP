import os
from dotenv import load_dotenv
import mysql.connector

load_dotenv(dotenv_path='../.env')

def test_conn():
    host = os.getenv("DB_HOST", "100.86.181.18")
    port = int(os.getenv("DB_PORT", 3317))
    user = os.getenv("DB_USER", "root")
    password = os.getenv("DB_PASSWORD", "Cor3@369")
    db = os.getenv("DB_NAME_FINANCE", "btggasify_finance_live")

    print(f"Testing mysql.connector with caching_sha2_password fixes...")
    
    # Try 1: with get_server_public_key=True
    try:
        print("Try 1: get_server_public_key=True...")
        conn = mysql.connector.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=db,
            ssl_disabled=True,
            get_server_public_key=True
        )
        print("Try 1 Succeeded!")
        conn.close()
        return
    except Exception as e:
        print("Try 1 Failed:", e)

    # Try 2: with auth_plugin='mysql_native_password'
    try:
        print("Try 2: auth_plugin='mysql_native_password'...")
        conn = mysql.connector.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=db,
            ssl_disabled=True,
            auth_plugin='mysql_native_password'
        )
        print("Try 2 Succeeded!")
        conn.close()
        return
    except Exception as e:
        print("Try 2 Failed:", e)

    # Try 3: with ssl_disabled=False (standard connection)
    try:
        print("Try 3: ssl_disabled=False...")
        conn = mysql.connector.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=db
        )
        print("Try 3 Succeeded!")
        conn.close()
        return
    except Exception as e:
        print("Try 3 Failed:", e)

if __name__ == "__main__":
    test_conn()
