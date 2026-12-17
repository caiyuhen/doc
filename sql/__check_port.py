import socket

# Try to connect to PostgreSQL
try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(5)
    result = sock.connect_ex(('127.0.0.1', 5432))
    if result == 0:
        print("PostgreSQL port 5432 is OPEN")
    else:
        print("PostgreSQL port 5432 is CLOSED")
    sock.close()
except Exception as e:
    print(f"Error checking port: {e}")