import asyncio
import aiomysql

async def main():
    host = "100.86.181.18"
    port = 3317
    user = "root"
    password = "Cor3@369"
    db = "btggasify_finance_live"

    print(f"Connecting to database {db} on {host}:{port}...")
    try:
        conn = await aiomysql.connect(
            host=host, port=port, user=user, password=password, db=db
        )
        async with conn.cursor() as cur:
            # Let's inspect proc_AR_GetARBook definer in information_schema.ROUTINES
            await cur.execute(
                "SELECT ROUTINE_NAME, DEFINER FROM information_schema.ROUTINES WHERE ROUTINE_SCHEMA = %s AND ROUTINE_NAME = 'proc_AR_GetARBook'",
                (db,)
            )
            routine = await cur.fetchone()
            print("Routine info:", routine)

            # Let's try to call it
            try:
                print("Executing CALL proc_AR_GetARBook(1, 1, 1, '2026-04-01', '2026-06-10')...")
                await cur.execute("CALL proc_AR_GetARBook(1, 1, 1, '2026-04-01', '2026-06-10')")
                res = await cur.fetchall()
                print("Result count:", len(res))
            except Exception as e:
                print("Call failed:", e)

        conn.close()
    except Exception as ex:
        print("Database error:", ex)

asyncio.run(main())
