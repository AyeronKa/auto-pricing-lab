import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

#This connects me to my database
conn = psycopg.connect(
    host="localhost",
    port=5433,
    dbname="insurance",
    user="postgres",
    password=os.getenv("DB_PASSWORD"),
)

print(conn.execute("SELECT version();").fetchone())