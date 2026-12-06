import sqlite3
conn=sqlite3.connect("database.db")
r=conn.execute("SELECT * FROM Users").fetchall()
print(r)