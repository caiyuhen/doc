import socket

# Check if PostgreSQL is accessible
def check_db():
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(5)
        result = sock.connect_ex(('localhost', 5432))
        sock.close()
        if result == 0:
            print("PostgreSQL port 5432 is accessible")
            return True
        else:
            print("PostgreSQL port 5432 is not accessible")
            return False
    except Exception as e:
        print(f"Error checking port: {e}")
        return False

check_db()