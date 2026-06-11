import asyncio
import os
import urllib.parse
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import text
from dotenv import load_dotenv

load_dotenv()

async def test_conn():
    db_user = urllib.parse.quote_plus(os.getenv('DB_USER'))
    db_password = urllib.parse.quote_plus(os.getenv('DB_PASSWORD'))
    db_host = os.getenv('DB_HOST')
    db_port = os.getenv('DB_PORT')
    db_name = os.getenv('DB_NAME_FINANCE', 'btggasify_finance_live')

    DATABASE_URL = (
        f"mysql+aiomysql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
    )
    print(f"Connecting using URL: mysql+aiomysql://{db_user}:***@{db_host}:{db_port}/{db_name}")

    engine = create_async_engine(DATABASE_URL, echo=True)
    try:
        async with engine.connect() as conn:
            print("Connected successfully!")
            res = await conn.execute(text("SELECT 1"))
            print("Query SELECT 1 output:", res.scalar())
            
            res2 = await conn.execute(text("SHOW TABLES"))
            tables = [r[0] for r in res2.fetchall()]
            print("Tables found:", len(tables), tables[:5])
    except Exception as e:
        print("Async connection error:", e)
    finally:
        await engine.dispose()

asyncio.run(test_conn())
