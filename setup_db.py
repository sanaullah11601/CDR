import mysql.connector
from mysql.connector import Error
from config import MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD

# Read SQL file
with open('database.sql', 'r') as f:
    sql_content = f.read()

# Connect to MySQL
connection = None
try:
    connection = mysql.connector.connect(
        host=MYSQL_HOST,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD
    )
    
    cursor = connection.cursor()
    
    # Split by semicolon and execute each statement
    statements = sql_content.split(';')
    
    for statement in statements:
        statement = statement.strip()
        if statement:
            print(f"Executing: {statement[:50]}...")
            cursor.execute(statement)
    
    connection.commit()
    print("✅ Database created successfully!")
    cursor.close()
    
except Error as e:
    print(f"❌ Error: {e}")
finally:
    if connection and connection.is_connected():
        connection.close()
