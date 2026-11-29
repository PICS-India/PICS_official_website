from django.db import connection
from django.db.utils import OperationalError


def check_database_connection():
    try:
        connection.ensure_connection()
        print("MySQL Database Connected Successfully!")
        return True
    except OperationalError as error:
        print("MySQL Database Connection Failed! Check .env credentials and MySQL service.")
        print(f"Error: {error}")
        return False
    except Exception as error:
        print("Unexpected Database Error!")
        print(f"Error: {error}")
        return False


def get_database_info():
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT DATABASE(), VERSION()")
            row = cursor.fetchone()

            if row and row[0]:
                print(f"Connected Database: {row[0]}")
                print(f"MySQL Version: {row[1]}")

                cursor.execute("SHOW TABLES")
                tables = [table[0] for table in cursor.fetchall()]
                print(f"Existing Tables ({len(tables)}): {tables}")
                return {
                    "database": row[0],
                    "version": row[1],
                    "tables": tables,
                }

            print("Connected to MySQL server, but no database is currently selected.")
            return None

    except Exception as error:
        print("Unable to fetch database information.")
        print(f"Error: {error}")
        return None
