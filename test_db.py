import psycopg2

conn = psycopg2.connect(
    dbname="myproject",
    user="postgres",
    password="Psql@07",
    host="localhost",
    port=5432
)
print("Connected!")
conn.close()