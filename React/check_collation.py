import pymysql
try:
    conn = pymysql.connect(host='100.86.181.18', port=3317, user='root', password='Cor3@369')
    cursor = conn.cursor()
    cursor.execute("SHOW VARIABLES LIKE 'collation%';")
    for row in cursor.fetchall():
        print(row)
    conn.close()
except Exception as e:
    print('Error:', e)
