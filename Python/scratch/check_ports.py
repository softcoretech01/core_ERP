import socket
import pymysql

host = '100.86.181.18'
ports = [3306, 3307, 3308, 3309, 3313, 3317]

for port in ports:
    print(f"--- Probing port {port} ---")
    # First check raw TCP socket connection
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(3)
    try:
        s.connect((host, port))
        print(f"Port {port}: TCP connection SUCCESSFUL")
        # Try to read the initial handshake packet
        try:
            banner = s.recv(1024)
            print(f"Port {port} Banner: {banner[:100]}")
        except Exception as read_err:
            print(f"Port {port} Banner Read Failed: {read_err}")
        s.close()
    except Exception as e:
        print(f"Port {port}: TCP connection FAILED: {e}")
        continue

    # Try standard MySQL connection
    # Config 1: root / Cor3@369
    # Config 2: root / M@nuf@c71n6
    # Config 3: btgsogdbu53r / FM0ipR$Zrt9eM
    credentials = [
        ('root', 'Cor3@369'),
        ('root', 'M@nuf@c71n6'),
        ('btgsogdbu53r', 'FM0ipR$Zrt9eM')
    ]
    for user, password in credentials:
        try:
            conn = pymysql.connect(
                host=host,
                port=port,
                user=user,
                password=password,
                connect_timeout=3
            )
            print(f"SUCCESS with {user} / {password} on port {port}!")
            with conn.cursor() as cursor:
                cursor.execute("SHOW DATABASES")
                print("Databases:", [r[0] for r in cursor.fetchall()])
            conn.close()
            break
        except Exception as conn_err:
            print(f"Auth Failed ({user} / {password}): {conn_err}")
