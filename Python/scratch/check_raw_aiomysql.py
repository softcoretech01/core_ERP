import asyncio
import os
import aiomysql
from dotenv import load_dotenv

load_dotenv()

async def test_raw():
    db_user = os.getenv('DB_USER')
    db_password = os.getenv('DB_PASSWORD')
    db_host = os.getenv('DB_HOST')
    db_port = int(os.getenv('DB_PORT', 3306))
    db_name = os.getenv('DB_NAME_FINANCE')

    print(f"Connecting to {db_host}:{db_port} as {db_user} using raw aiomysql...")
    try:
        conn = await aiomysql.connect(
            host=db_host,
            port=db_port,
            user=db_user,
            password=db_password,
            db=db_name,
            connect_timeout=10
        )
        print("Raw aiomysql connected successfully!")
        async with conn.cursor() as cur:
            await cur.execute("SELECT 1")
            res = await cur.fetchone()
            print("Query SELECT 1 output:", res)
        conn.close()
    except Exception as e:
        print("Raw aiomysql connection error:", e)

asyncio.run(test_raw())
