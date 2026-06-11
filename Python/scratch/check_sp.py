import asyncio
import aiomysql

async def main():
    host = "100.86.181.18"
    port = 3317
    user = "root"
    password = "Cor3@369"
    db = "btggasify_live"

    print(f"Connecting to database {db} on {host}:{port}...")
    try:
        conn = await aiomysql.connect(
            host=host, port=port, user=user, password=password, db=db
        )
        async with conn.cursor() as cur:
            # Check procedures in information_schema.routines
            await cur.execute(
                "SELECT ROUTINE_NAME, DEFINER FROM information_schema.ROUTINES WHERE ROUTINE_SCHEMA = %s AND ROUTINE_TYPE = 'PROCEDURE'",
                (db,)
            )
            routines = await cur.fetchall()
            print(f"Total routines found: {len(routines)}")
            print("Definers summary:")
            definers = {}
            for name, definer in routines:
                definers[definer] = definers.get(definer, 0) + 1
            for def_user, count in definers.items():
                print(f" - {def_user}: {count} procedures")

            # Re-test calling the procedure
            print("\nRe-testing CALL GetUserById(158, 1)...")
            try:
                await cur.execute("CALL GetUserById(158, 1)")
                res = await cur.fetchall()
                print("Result rows:", len(res))
                if res:
                    print("First row data:", res[0])
            except Exception as e:
                print("Procedure call failed:", e)

        conn.close()
    except Exception as ex:
        print("Database error:", ex)

asyncio.run(main())
