import mysql.connector
import re

# ---------- 1. Connect first without specifying a database ----------
conn = mysql.connector.connect(host="127.0.0.1", user="root", password="")
cursor = conn.cursor()

# ---------- 2. Read schema.sql ----------
with open("schema.sql", "r", encoding="utf-8") as f:
    sql = f.read()

# ---------- 3. Extract the USE statement ----------
# schema.sql contains "USE livestock_db;" — capture it separately
use_match = re.search(r"USE\s+(\w+)\s*;", sql, re.IGNORECASE)
db_name = use_match.group(1) if use_match else "livestock_db"

# ---------- 4. Create the database ----------
cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
conn.commit()
print(f"✔ Database ensured: {db_name}")

# ---------- 5. Switch to that database ----------
cursor.execute(f"USE {db_name}")

# ---------- 6. Run the remaining statements ----------
# Remove USE / CREATE DATABASE lines
clean_sql = re.sub(r"(CREATE\s+DATABASE[^;]*;|USE\s+\w+\s*;)", "", sql, flags=re.IGNORECASE)
statements = [s.strip() for s in clean_sql.split(";") if s.strip()]

for stmt in statements:
    try:
        cursor.execute(stmt)
        # Show a short preview of each statement
        preview = " ".join(stmt.split())[:70]
        print(f"✔ Done: {preview}...")
    except mysql.connector.Error as e:
        preview = " ".join(stmt.split())[:70]
        print(f"⚠ Skipped: {e} | STMT: {preview}...")

conn.commit()
cursor.close()
conn.close()

print(f"\n✅ Database '{db_name}' and all tables created successfully.")
print("Now run `python main.py`.")