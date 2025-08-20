import pyodbc

def get_connection():
    try:
        conn = pyodbc.connect(
            "Driver={ODBC Driver 17 for SQL Server};"
            "Server=localhost;"
            "Database=HOSPITALDB;"
            "Trusted_Connection=yes;"
        )
        return conn
    except Exception as e:
        print(f"Error connecting to the database: {e}")
        return None
