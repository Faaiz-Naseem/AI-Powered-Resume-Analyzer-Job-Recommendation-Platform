import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

conn = psycopg2.connect(
    dbname="myproject",
    user="postgres",
    password=os.getenv("DB_PASSWORD"),
    host="localhost",
    port=5432
)
print("Connected!")
conn.close()