#!/usr/bin/env python3
"""
MySQL Root Password Reset Script for Windows
Run this as Administrator
"""

import subprocess
import os
import sys
import tempfile

print("="*60)
print("MySQL Root Password Reset Script")
print("="*60)
print("\nThis script will reset the MySQL root password to 'admin123'\n")

# MySQL installation path
mysql_path = r"C:\Program Files\MySQL\MySQL Server 8.0\bin"
mysql_cmd = os.path.join(mysql_path, "mysql.exe")
mysqladmin_cmd = os.path.join(mysql_path, "mysqladmin.exe")

if not os.path.exists(mysql_cmd):
    print("❌ MySQL not found at:", mysql_path)
    sys.exit(1)

print("Step 1: Checking if running as Administrator...")
try:
    # Check if running as admin
    import ctypes
    is_admin = ctypes.windll.shell.IsUserAnAdmin()
    if not is_admin:
        print("❌ This script must be run as Administrator!")
        print("   Right-click PowerShell and select 'Run as Administrator'")
        sys.exit(1)
    print("✅ Running as Administrator\n")
except Exception as e:
    print(f"⚠️  Warning: {e}\n")

print("Step 2: Creating SQL script to reset password...")
sql_script = """
ALTER USER 'root'@'localhost' IDENTIFIED BY 'admin123';
FLUSH PRIVILEGES;
"""

# Write SQL to temp file
with tempfile.NamedTemporaryFile(mode='w', suffix='.sql', delete=False) as f:
    f.write(sql_script)
    sql_file = f.name

print("✅ SQL script created\n")

print("Step 3: Attempting to reset password using mysqladmin...")
try:
    # Try with empty password first (safe mode)
    result = subprocess.run(
        [mysqladmin_cmd, '-u', 'root', '-proot', 'password', 'admin123'],
        capture_output=True,
        text=True,
        timeout=5
    )
    
    if result.returncode == 0:
        print("✅ Password reset successfully!")
        print("   New password: admin123")
    else:
        print(f"❌ Failed: {result.stderr}")
        
except Exception as e:
    print(f"❌ Error: {e}")
finally:
    # Clean up
    if os.path.exists(sql_file):
        os.remove(sql_file)

print("\n" + "="*60)
print("If the reset was successful, use password: admin123")
print("="*60)
