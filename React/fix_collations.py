import pymysql

databases = [
    'btggasify_finance_live',
    'btggasify_masterpanel_live'
]

try:
    conn = pymysql.connect(host='100.86.181.18', port=3317, user='root', password='Cor3@369')
    cursor = conn.cursor()
    
    for db in databases:
        print(f"Fixing database: {db}")
        try:
            cursor.execute(f"USE {db};")
            cursor.execute("SHOW TABLES;")
            tables = cursor.fetchall()
            for (table_name,) in tables:
                if ' ' in table_name or '-' in table_name:
                    print(f"  Skipping weird table: {table_name}")
                    continue
                print(f"  Converting table: {table_name}")
                cursor.execute(f"ALTER TABLE `{table_name}` CONVERT TO CHARACTER SET utf8mb4 COLLATE utf8mb4_uca1400_ai_ci;")
            conn.commit()
        except Exception as e:
            print(f"Error on {db}: {e}")

    conn.close()
    print("Collation fix complete.")
except Exception as e:
    print('Connection Error:', e)
