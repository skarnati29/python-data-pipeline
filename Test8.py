import sqlite3
conn = sqlite3.connect("company.db")
cursor = conn.cursor()
for row in cursor.execute("SELECT * FROM exchange_rates"):
    print(row)
conn.close()