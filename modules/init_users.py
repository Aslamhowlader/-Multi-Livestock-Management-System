import mysql.connector
from modules.auth_logic import hash_password, generate_salt

DB = {
    "host": "127.0.0.1",
    "user": "root",
    "password": "",
    "database": "livestock_db",
}

conn = mysql.connector.connect(**DB)
cur = conn.cursor()

# 1. Create the users table if it doesn't exist
cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(200) NOT NULL,
    salt VARCHAR(50) NOT NULL,
    role ENUM('admin','user') DEFAULT 'user',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# 2. Generate a fresh salt + hash for the default admin
salt = generate_salt()
hash_ = hash_password("admin123", salt)

# 3. Check if the admin user already exists
cur.execute("SELECT id FROM users WHERE username=%s", ("admin",))
row = cur.fetchone()

if row:
    # If admin exists, update the password to the new hash
    cur.execute(
        "UPDATE users SET password_hash=%s, salt=%s, role='admin' "
        "WHERE username=%s",
        (hash_, salt, "admin")
    )
    print("✅ Admin updated: admin / admin123")
else:
    # Otherwise, create the admin user
    cur.execute(
        "INSERT INTO users (username, password_hash, salt, role) "
        "VALUES (%s,%s,%s,%s)",
        ("admin", hash_, salt, "admin")
    )
    print("✅ Admin created: admin / admin123")

conn.commit()
cur.close()
conn.close()
print("✅ users table ready")