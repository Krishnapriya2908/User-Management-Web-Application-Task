import sqlite3
conn=sqlite3.connect("Database.db")
conn.execute("DELETE FROM Users WHERE id=3")
conn.commit()
conn.close()