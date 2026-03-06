import psycopg2

def create_connection():
    conn = psycopg2.connect(
        host="localhost",
        database="traffic_db",
        user="postgres",
        password="yourpassword"  # change to your pgadmin password
    )
    return conn