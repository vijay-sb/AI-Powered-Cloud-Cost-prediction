import pyodbc
import os
import json
from dotenv import load_dotenv

load_dotenv()

server = os.getenv('DB_SERVER')
db = os.getenv('DB_NAME')
user = os.getenv('DB_USER')
pwd = os.getenv('DB_PASSWORD')

with open('debug_conn.json', 'w', encoding='utf-8') as f:
    json.dump({'server': server, 'db': db, 'user': user, 'pwd_len': len(pwd) if pwd else 0}, f)

conn_str = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    f"SERVER={server};"
    f"DATABASE={db};"
    f"UID={user};"
    f"PWD={pwd};"
    "Encrypt=yes;"
    "TrustServerCertificate=yes;"
)

try:
    conn = pyodbc.connect(conn_str, timeout=10)
    print("SUCCESS")
    conn.close()
except Exception as e:
    with open('conn_error.txt', 'w', encoding='utf-8') as f:
        f.write(str(e))
    print("FAILED - see conn_error.txt")
