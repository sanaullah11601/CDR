import mysql.connector
from mysql.connector import Error

print("Testing MySQL connection with different methods...\n")

# Test 1: Empty password with localhost
print("Test 1: Empty password with localhost")
try:
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password=''
    )
    print("✅ SUCCESS")
    conn.close()
except Error as e:
    print(f"❌ {e}")

# Test 2: 127.0.0.1 instead of localhost
print("\nTest 2: 127.0.0.1 instead of localhost")
try:
    conn = mysql.connector.connect(
        host='127.0.0.1',
        user='root',
        password=''
    )
    print("✅ SUCCESS")
    conn.close()
except Error as e:
    print(f"❌ {e}")

# Test 3: With auth_plugin
print("\nTest 3: Empty password with auth_plugin")
try:
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        auth_plugin='mysql_native_password'
    )
    print("✅ SUCCESS")
    conn.close()
except Error as e:
    print(f"❌ {e}")

# Test 4: With connection attributes
print("\nTest 4: Check MySQL version/info")
try:
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        use_pure=True
    )
    cursor = conn.cursor()
    cursor.execute("SELECT VERSION()")
    result = cursor.fetchone()
    print(f"✅ SUCCESS - MySQL Version: {result[0]}")
    cursor.close()
    conn.close()
except Error as e:
    print(f"❌ {e}")

print("\n" + "="*50)
print("If Test 3 or 4 worked, use that configuration")
