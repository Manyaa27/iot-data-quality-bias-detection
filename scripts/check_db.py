import sqlite3

conn = sqlite3.connect("database/sensor_data.db")
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM sensor_readings;")
print("Total rows:", cursor.fetchone()[0])

cursor.execute("""
SELECT sensor_id, AVG(temperature)
FROM sensor_readings
GROUP BY sensor_id;
""")

print("\nAverage temperature per sensor:")
for row in cursor.fetchall():
    print(row)

conn.close()
