import psycopg2
import datetime
import os

DB_URL = "postgresql://postgres:Twinsaitech%40026@db.gfsmksnnyrpqlnyuziyu.supabase.co:5432/postgres"

BACKUP_DIR = "backups"
os.makedirs(BACKUP_DIR, exist_ok=True)

date = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
file_path = f"{BACKUP_DIR}/backup_{date}.sql"

conn = psycopg2.connect(DB_URL)
cursor = conn.cursor()

with open(file_path, "w") as f:
    for table in ["main_contactmessage"]:  # add more tables if needed
        cursor.execute(f"SELECT * FROM {table};")
        rows = cursor.fetchall()
        f.write(f"-- Data from {table}\n")
        for row in rows:
            f.write(str(row) + "\n")

cursor.close()
conn.close()

print("Backup created:", file_path)