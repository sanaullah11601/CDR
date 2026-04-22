import mysql.connector
from mysql.connector import Error

passwords_to_try = [
    '',
    'root',
    'password',
    'mysql',
    'admin',
    'test',
    '123456',
    '12345',
    '1234',
    '123',
    'root@123',
    'Root@123',
    'admin@123',
    'password123',
    'Haris',
    'haris',
    'HARIS',
    'Haris@123',
    'haris123',
]

print("Trying common MySQL passwords...\n")

for pwd in passwords_to_try:
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password=pwd
        )
        print(f"✅ SUCCESS! Password is: '{pwd}'")
        cursor = conn.cursor()
        cursor.execute("SELECT VERSION()")
        result = cursor.fetchone()
        print(f"   MySQL Version: {result[0]}")
        cursor.close()
        conn.close()
        break
    except Error as e:
        if pwd:
            print(f"❌ '{pwd}' - Access denied")
        else:
            print(f"❌ (empty password) - Access denied")
else:
    print("\n⚠️ None of the common passwords worked!")
    print("\nYou may need to reset MySQL password:")
    print("1. Stop MySQL service")
    print("2. Start with --skip-grant-tables")
    print("3. Reset the root password")
