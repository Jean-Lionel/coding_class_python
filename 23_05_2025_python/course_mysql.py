import mysql.connector

def connect_to_database():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='jean',
            password='lion',
            database='coding_team'
        )
        print("Connection to MySQL database successful!")
        return connection
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        return None
    
    
if __name__ == "__main__":
    db_connection = connect_to_database()
    if db_connection:
        db_connection.close()
        print("Database connection closed.")